from datetime import date, timedelta
from decimal import Decimal

from models import InventoryItem, Product
from planner import calculate_purchase_needs
from order_validator import validate_and_price_order
from write_off_validator import find_items_to_write_off


def test_basic_need_calculation():
    products = [Product(1, "Роза", Decimal("250"), "Цветы")]
    inventory = [InventoryItem(1, 10, "Зал", None)]
    res = calculate_purchase_needs(products, inventory, {1: 5.0}, planning_days=14)
    assert res[0]["need"] == 60


def test_risk_of_spoilage_zeroes_need():
    products = [Product(2, "Тюльпан", Decimal("150"), "Цветы", shelf_life_days=3)]
    inventory = [InventoryItem(2, 100, "Зал", date.today() + timedelta(days=2))]
    res = calculate_purchase_needs(products, inventory, {2: 5.0})
    assert res[0]["need"] == 0
    assert res[0]["reason"] == "риск списания"


def test_insufficient_stock():
    products = [Product(1, "Роза", Decimal("250"), "Цветы")]
    ok, _, _, _ = validate_and_price_order([(1, 10)], {1: 3}, products)
    assert not ok


def test_sufficient_stock_and_discount():
    products = [Product(1, "Роза", Decimal("100"), "Цветы")]
    ok, total, _, _ = validate_and_price_order(
        [(1, 2)], {1: 10}, products, discount_percent=Decimal("10"))
    assert ok and total == Decimal("180.00")


def test_expired_item_detected():
    products = [Product(7, "Хризантема", Decimal("320"), "Цветы", shelf_life_days=5)]
    inventory = [InventoryItem(7, 8, "Зал", date.today() - timedelta(days=1))]
    res = find_items_to_write_off(products, inventory, {7: 4.0})
    assert len(res) == 1
    assert res[0]["reason"] == "Срок истёк"