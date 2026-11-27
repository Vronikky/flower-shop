from decimal import Decimal
from models import Product, OrderItem


def validate_and_price_order(
 cart: list[tuple[int, int]],
 stock: dict[int, int],
 products: list[Product],
 discount_percent: Decimal = Decimal("0"),
) -> tuple[bool, Decimal, list[OrderItem], list[str]]:
 """Возвращает (ok, total, items, messages)."""
 product_by_id = {p.id: p for p in products}
 items: list[OrderItem] = []
 messages: list[str] = []
 ok = True

 for pid, qty in cart:
 if pid not in product_by_id:
 ok = False
 messages.append(f"Товар {pid} не найден")
 continue
 if qty <= 0:
 ok = False
 messages.append(f"Некорректное количество для {pid}")
 continue
 available = stock.get(pid, 0)
 p = product_by_id[pid]
 if qty > available:
 ok = False
 messages.append(
 f"Недостаточно товара '{p.name}': нужно {qty}, есть {available}"
 )
 continue
 line_total = (p.price * qty).quantize(Decimal("0.01"))
 messages.append(f"[OK] {p.name} x{qty} = {line_total} руб.")
 items.append(OrderItem(pid, qty, p.price))

 if not ok:
 return False, Decimal("0"), items, messages

 total = sum(
 (it.unit_price * it.quantity for it in items),
 start=Decimal("0"),
 )
 discount_amount = (total * discount_percent / Decimal("100")).quantize(Decimal("0.01"))
 final_total = (total - discount_amount).quantize(Decimal("0.01"))
 if discount_percent > 0:
 messages.append(f"Скидка {discount_percent}%: -{discount_amount} руб.")
 messages.append(f"ИТОГО: {final_total} руб.")
 return True, final_total, items, messages

def load_from_db():
 from db import fetch_all
 products = [
 Product(id=r["id"], name=r["name"], price=r["price"],
 category=r["category"] or "")
 for r in fetch_all(
 "SELECT id, name, price, category FROM products WHERE is_active = TRUE")
 ]
 stock = {
 r["product_id"]: r["quantity"]
 for r in fetch_all(
 "SELECT product_id, SUM(quantity) AS quantity "
 "FROM inventory GROUP BY product_id")
 }
 return products, stock


if __name__ == "__main__":
 from db import is_available
 if is_available():
 products, stock = load_from_db()
 else:
 print("[WARN] БД недоступна, использую демо-данные")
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

# if __name__ == "__main__":
#  products = [
#  Product(1, "Роза красная 60 см", Decimal("250"), "Срезанные цветы"),
#  Product(2, "Тюльпан жёлтый", Decimal("150"), "Срезанные цветы"),
#  Product(3, "Грунт универсал 10 л", Decimal("350"), "Грунты"),
#  Product(4, "Гортензия белая", Decimal("480"), "Срезанные цветы"),
#  ]
#  stock = {1: 500, 2: 40, 3: 25, 4: 3}
#
#  print("=== ПРОВЕРКА ЗАКАЗА #1001 ===")
#  ok, total, _, msgs = validate_and_price_order(
#  [(1, 5), (3, 1), (4, 10)], stock, products)
#  for m in msgs:
#  print(m)
#  print(f"--- Результат: {'OK' if ok else 'ЗАКАЗ НЕ МОЖЕТ БЫТЬ ОФОРМЛЕН'} ---\n")
#
#  print("=== ПРОВЕРКА ЗАКАЗА #1002 ===")
#  ok, total, _, msgs = validate_and_price_order(
#  [(2, 3), (1, 2)], stock, products, discount_percent=Decimal("10"))
#  for m in msgs:
#  print(m)
#  print(f"--- Результат: {'OK' if ok else 'ЗАКАЗ НЕ МОЖЕТ БЫТЬ ОФОРМЛЕН'} ---")