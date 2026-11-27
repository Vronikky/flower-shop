from datetime import date, timedelta
from decimal import Decimal

from db import fetch_all, is_available
from models import Product, InventoryItem
from planner import calculate_purchase_needs, print_purchase_plan, load_from_db
from order_validator import validate_and_price_order
from write_off_validator import find_items_to_write_off, print_write_off_report


def header(n: int, total: int, title: str):
    print("\n" + "#" * 92)
    print(f"# {n}/{total}. {title}")
    print("#" * 92)


def demo_purchase_plan():
    if is_available():
        products, inventory, sales = load_from_db()
    else:
        products = [
            Product(1, "Роза красная 60 см", Decimal("250"), "Срезанные цветы", shelf_life_days=5),
            Product(2, "Тюльпан жёлтый", Decimal("150"), "Срезанные цветы", shelf_life_days=3),
            Product(3, "Грунт универсал 10 л", Decimal("350"), "Грунты"),
        ]
        inventory = [
            InventoryItem(1, 120, "Торговый зал"),
            InventoryItem(2, 40, "Торговый зал", date.today()),
            InventoryItem(3, 25, "Склад"),
        ]
        sales = {1: 18.5, 2: 12.0, 3: 2.1}
    print_purchase_plan(calculate_purchase_needs(products, inventory, sales))


def demo_order_validation():
    if is_available():
        from order_validator import load_from_db as lv
        products, stock = lv()
    else:
        products = [
            Product(1, "Роза красная 60 см", Decimal("250"), "Срезанные цветы"),
            Product(2, "Тюльпан жёлтый", Decimal("150"), "Срезанные цветы"),
            Product(3, "Грунт универсал 10 л", Decimal("350"), "Грунты"),
            Product(4, "Гортензия белая", Decimal("480"), "Срезанные цветы"),
        ]
        stock = {1: 500, 2: 40, 3: 25, 4: 3}

    print("=== ПРОВЕРКА ЗАКАЗА #1001 ===")
    ok, _, _, msgs = validate_and_price_order([(1, 5), (3, 1), (4, 10)], stock, products)
    print("\n".join(msgs))
    print(f"--- Результат: {'OK' if ok else 'ЗАКАЗ НЕ МОЖЕТ БЫТЬ ОФОРМЛЕН'} ---")

    print("\n=== ПРОВЕРКА ЗАКАЗА #1002 ===")
    ok, _, _, msgs = validate_and_price_order(
        [(2, 3), (1, 2)], stock, products, discount_percent=Decimal("10"))
    print("\n".join(msgs))
    print(f"--- Результат: {'OK' if ok else 'ЗАКАЗ НЕ МОЖЕТ БЫТЬ ОФОРМЛЕН'} ---")


def demo_write_off():
    if is_available():
        from write_off_validator import load_from_db as lw
        products, inventory, sales = lw()
    else:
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


def demo_read_orders():
    """Демонстрация связи Python ↔ БД ↔ Java: читаем заказы, созданные Java-сервером."""
    if not is_available():
        print("[WARN] БД недоступна — пропускаю блок чтения заказов")
        return

    rows = fetch_all("""
        SELECT o.id, o.user_id, o.status, o.total_amount, o.created_at,
               COUNT(oi.id) AS items_count
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        GROUP BY o.id, o.user_id, o.status, o.total_amount, o.created_at
        ORDER BY o.id
    """)
    print(f"Всего заказов в БД: {len(rows)}")
    print(f"{'ID':<6}{'User':<8}{'Статус':<14}{'Сумма':>12}{'Позиций':>10} Создан")
    print("-" * 92)
    for r in rows:
        print(f"{r['id']:<6}{r['user_id']:<8}{r['status']:<14}"
              f"{r['total_amount']:>12}{r['items_count']:>10} "
              f"{r['created_at']:%Y-%m-%d %H:%M}")
    print("-" * 92)


if __name__ == "__main__":
    header(1, 4, "РАСЧЁТ ПОТРЕБНОСТИ В ЗАКУПКЕ")
    demo_purchase_plan()

    header(2, 4, "ВАЛИДАЦИЯ И РАСЧЁТ ЗАКАЗА")
    demo_order_validation()

    header(3, 4, "ВЫЯВЛЕНИЕ ПОЗИЦИЙ К СПИСАНИЮ")
    demo_write_off()

    header(4, 4, "ЗАКАЗЫ В БД (созданные Java-сервером)")
    demo_read_orders()
    print()