from dataclasses import dataclass, field
from decimal import Decimal
from typing import List


# 1. Category Model
@dataclass(frozen=True)
class Category:
    category_id: int
    name: str


# 2. Price Model
@dataclass(frozen=True)
class Price:
    amount: Decimal
    currency: str = "INR"


# 3. Quantity Model
@dataclass(frozen=True)
class Quantity:
    value: int


# 4. Rating Model
@dataclass(frozen=True)
class Rating:
    score: float
    review: str


# 5. Product Model
@dataclass
class Product:
    product_id: int
    name: str
    category: Category
    price: Price
    rating: Rating


# 6. Cart Model
@dataclass
class CartItem:
    product: Product
    quantity: Quantity


@dataclass
class Cart:
    cart_id: int
    items: List[CartItem] = field(default_factory=list)


# 7. Order Model
@dataclass
class Order:
    order_id: int
    cart: Cart
    status: str = "Pending"