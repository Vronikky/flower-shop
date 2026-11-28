from datetime import date
from decimal import Decimal

from models import InventoryItem, Product


def find_items_to_write_off(
    products: list[Product],
    inventory: list[InventoryItem],
    avg_daily_sales: dict[int, float],
    critical_days: int = 2,
) -> list[dict]:
    product_by_id = {p.id: p for p in products}
    result = []
    today = date.today()

    for item in inventory:
        if item.expiry_date is None:
            continue
        days_left = (item.expiry_date - today).days
        avg = avg_daily_sales.get(item.product_id, 0.0)
        reason = None

        if days_left <= 0:
            reason = "Срок истёк"
        elif days_left <= critical_days:
            reason = "Истекает срок"
        elif item.quantity > avg * days_left:
            reason = "Не успеет продаться"

        if reason:
            p = product_by_id[item.product_id]
            result.append({
                "product_id": item.product_id,
                "name": p.name,
                "quantity": item.quantity,
                "expiry": item.expiry_date.isoformat(),
                "days_left": days_left,
                "reason": reason,
                "loss_cost": (p.price * item.quantity).quantize(Decimal("0.01")),
            })
    return result


def print_write_off_report(items: list[dict]) -> None:
    print("=" * 92)
    print("ПОЗИЦИИ, ТРЕБУЮЩИЕ СПИСАНИЯ")
    print("=" * 92)
    print(f"{'ID':<4}{'Товар':<28}{'Остаток':>10}{'Срок':>14}"
          f"{'Дней':>8} Причина")
    print("-" * 92)

    total_units = 0
    total_cost = Decimal("0")
    for r in items:
        print(f"{r['product_id']:<4}{r['name']:<28}{r['quantity']:>10}"
              f"{r['expiry']:>14}{r['days_left']:>8} {r['reason']}")
        total_units += r["quantity"]
        total_cost += r["loss_cost"]

    print("-" * 92)
    print(f"Итого к списанию: {total_units} ед. на сумму {total_cost} руб.")
    print("=" * 92)


def load_from_db():
    from db import fetch_all
    products = [
        Product(id=r["id"], name=r["name"], price=r["price"],
                category=r["category"] or "", shelf_life_days=r["shelf_life_days"])
        for r in fetch_all(
            "SELECT p.id, p.name, p.price, c.name AS category, p.shelf_life_days "
            "FROM products p "
            "LEFT JOIN categories c ON p.category_id = c.id"
            " WHERE p.is_active = TRUE")
    ]
    inventory = [
        InventoryItem(
            product_id=r["product_id"], quantity=r["quantity"],
            warehouse_location=r["warehouse_location"],
            expiry_date=r["expiry_date"])
        for r in fetch_all(
            "SELECT product_id, quantity, warehouse_location, expiry_date "
            "FROM inventory WHERE expiry_date IS NOT NULL")
    ]
    sales_rows = fetch_all("""
        SELECT oi.product_id,
               COALESCE(SUM(oi.quantity), 0) / 30.0 AS avg_daily
        FROM order_items oi
        JOIN orders o ON o.id = oi.order_id
        WHERE o.created_at >= NOW() - INTERVAL '30 days'
        GROUP BY oi.product_id
    """)
    sales = {r["product_id"]: float(r["avg_daily"]) for r in sales_rows}
    return products, inventory, sales


if __name__ == "__main__":
    from datetime import timedelta
    from db import is_available

    if is_available():
        products, inventory, sales = load_from_db()
    else:
        print("[WARN] БД недоступна, использую демо-данные")
        products = [
            Product(2, "Тюльпан жёлтый", Decimal("150"), "Срезанные цветы", shelf_life_days=3),
            Product(7, "Хризантема кустовая", Decimal("320"), "Срезанные цветы", shelf_life_days=5),
        ]
        inventory = [
            InventoryItem(2, 40, "Торговый зал", date.today() + timedelta(days=1)),
            InventoryItem(7, 8, "Торговый зал", date.today()),
        ]
        sales = {2: 12.0, 7: 4.0}

    print_write_off_report(find_items_to_write_off(products, inventory, sales))