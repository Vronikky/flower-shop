from datetime import date, timedelta
from decimal import Decimal

from models import InventoryItem, Product


def calculate_purchase_needs(
    products: list[Product],
    inventory: list[InventoryItem],
    avg_daily_sales: dict[int, float],
    planning_days: int = 14,
    spoilage_threshold: int = 3,
) -> list[dict]:
    product_by_id = {p.id: p for p in products}
    stock_by_id: dict[int, int] = {}
    for item in inventory:
        stock_by_id[item.product_id] = (
            stock_by_id.get(item.product_id, 0) + item.quantity
        )

    results = []
    today = date.today()

    for pid, product in product_by_id.items():
        stock = stock_by_id.get(pid, 0)
        avg = avg_daily_sales.get(pid, 0.0)
        base_need = max(0, int(avg * planning_days) - stock)

        expiry_str = "—"
        reason = ""

        if product.shelf_life_days is not None:
            dates = [
                i.expiry_date
                for i in inventory
                if i.product_id == pid and i.expiry_date is not None
            ]
            if dates:
                nearest = min(dates)
                days_left = (nearest - today).days
                expiry_str = f"{days_left} дн."
                expected_sales = avg * max(days_left, 0)
                if stock > expected_sales + spoilage_threshold:
                    base_need = 0
                    reason = "риск списания"

        results.append({
            "product_id": pid,
            "name": product.name,
            "stock": stock,
            "avg_daily_sales": avg,
            "expiry": expiry_str,
            "need": base_need,
            "reason": reason,
        })
    return results


def print_purchase_plan(results: list[dict]) -> None:
    print("=" * 92)
    print("РАСЧЁТ ПОТРЕБНОСТИ В ЗАКУПКЕ (горизонт: 14 дней)")
    print("=" * 92)
    print(f"{'ID':<4}{'Товар':<26}{'Остаток':>10}{'Ср.прод./д':>14}"
          f"{'Срок':>10}{'Закупка':>10} Причина")
    print("-" * 92)

    total_need = 0
    count = 0
    for r in results:
        print(f"{r['product_id']:<4}{r['name']:<26}{r['stock']:>10}"
              f"{r['avg_daily_sales']:>14.1f}{r['expiry']:>10}"
              f"{r['need']:>10} {r['reason']}")
        total_need += r["need"]
        if r["need"] > 0:
            count += 1

    print("-" * 92)
    print(f"Итого: {count} позиций к закупке, {total_need} ед.")
    print("=" * 92)


def load_from_db():
    from db import fetch_all

    products = [
        Product(
            id=r["id"], name=r["name"], price=r["price"],
            category=r["category"] or "", unit=r["unit"],
            shelf_life_days=r["shelf_life_days"],
        )
        for r in fetch_all("""
            SELECT p.id, p.name, p.price, c.name AS category, p.unit, p.shelf_life_days
            FROM products p
            LEFT JOIN categories c ON p.category_id = c.id 
            WHERE p.is_active = TRUE
        """)
    ]

    inventory = [
        InventoryItem(
            product_id=r["product_id"], quantity=r["quantity"],
            warehouse_location=r["warehouse_location"],
            expiry_date=r["expiry_date"],
        )
        for r in fetch_all("""
            SELECT product_id, quantity, warehouse_location, expiry_date
            FROM inventory
        """)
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
    from db import is_available

    if is_available():
        products, inventory, sales = load_from_db()
    else:
        print("[WARN] БД недоступна, использую демо-данные")
        products = [
            Product(1, "Роза красная 60 см", Decimal("250"), "Срезанные цветы", shelf_life_days=5),
            Product(2, "Тюльпан жёлтый", Decimal("150"), "Срезанные цветы", shelf_life_days=3),
            Product(3, "Грунт универсал 10 л", Decimal("350"), "Грунты"),
            Product(4, "Гортензия белая", Decimal("480"), "Срезанные цветы", shelf_life_days=7),
            Product(5, "Лопата штыковая", Decimal("690"), "Инвентарь"),
        ]
        inventory = [
            InventoryItem(1, 120, "Торговый зал", None),
            InventoryItem(2, 40, "Торговый зал", date.today() + timedelta(days=1)),
            InventoryItem(3, 25, "Склад", None),
            InventoryItem(4, 15, "Теплица", date.today() + timedelta(days=6)),
        ]
        sales = {1: 18.5, 2: 12.0, 3: 2.1, 4: 6.0, 5: 1.2}

    print_purchase_plan(calculate_purchase_needs(products, inventory, sales))