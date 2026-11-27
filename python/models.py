from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal
from enum import Enum


class OrderStatus(str, Enum):
    CREATED = "CREATED"
    PAID = "PAID"
    ASSEMBLED = "ASSEMBLED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class WriteOffReason(str, Enum):
    EXPIRED = "EXPIRED"
    DAMAGED = "DAMAGED"
    LOSS = "LOSS"


@dataclass
class Product:
    id: int
    name: str
    price: Decimal
    category: str
    unit: str = "шт"
    shelf_life_days: int | None = None


@dataclass
class InventoryItem:
    product_id: int
    quantity: int
    warehouse_location: str
    expiry_date: date | None = None


@dataclass
class OrderItem:
    product_id: int
    quantity: int
    unit_price: Decimal
    discount_percent: Decimal = Decimal("0")


@dataclass
class Order:
    id: int
    user_id: int
    status: OrderStatus = OrderStatus.CREATED
    items: list[OrderItem] = field(default_factory=list)

    def total(self) -> Decimal:
        s = Decimal("0")
        for it in self.items:
            line = it.unit_price * it.quantity
            line *= (Decimal("1") - it.discount_percent / Decimal("100"))
            s += line
        return s.quantize(Decimal("0.01"))


@dataclass
class WriteOff:
    product_id: int
    quantity: int
    reason: WriteOffReason
    write_off_date: date