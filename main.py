from decimal import Decimal

from models.records import (
    Category,
    Price,
    Quantity,
    Rating,
    Product,
    CartItem,
    Cart,
    Order
)

# Create Category
category = Category(1, "Electronics")

# Create Price
price = Price(Decimal("15000"), "INR")

# Create Rating
rating = Rating(4.5, "Excellent product")

# Create Product
product = Product(
    101,
    "Laptop",
    category,
    price,
    rating
)

# Create Quantity
quantity = Quantity(2)

# Create Cart
cart = Cart(1)
cart.items.append(CartItem(product, quantity))

# Create Order
order = Order(1001, cart)

# Display Product Information
print("===== PRODUCT INFORMATION =====")
print("Product ID:", product.product_id)
print("Product Name:", product.name)
print("Category:", product.category.name)
print("Price:", product.price.amount, product.price.currency)
print("Rating:", product.rating.score)

# Display Cart Information
print("\n===== CART INFORMATION =====")
print("Cart ID:", cart.cart_id)
print("Quantity:", quantity.value)

# Display Order Information
print("\n===== ORDER INFORMATION =====")
print("Order ID:", order.order_id)
print("Order Status:", order.status)
# Test Mutable and Immutable

print("\n===== MUTABLE TEST =====")

product.name = "Gaming Laptop"
print("Updated Product Name:", product.name)

print("\n===== IMMUTABLE TEST =====")

try:
    price.amount = Decimal("20000")
except Exception as error:
    print("Price cannot be changed:", error)