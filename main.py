import random

from product import Product
from product_manager import ProductManager
from cart import Cart


manager = ProductManager()

manager.add_product(Product("Laptop", 80000, 3))
manager.add_product(Product("Mis", 2000, 10))
manager.add_product(Product("Tastatura", 5000, 5))
manager.add_product(Product("Monitor", 25000, 4))

print("\n--- Inventar ---")
manager.display_products()
print(f"Ukupno u inventaru: {manager.calculate_total_value():.2f} RSD")

cart = Cart()

selected_products = random.sample(manager.products, 3)

for product in selected_products:
    cart.add_to_cart(product)

print("\n--- Sadrzaj korpe ---")
cart.display_cart()

print(f"Ukupno za naplatu: {cart.calculate_total():.2f} RSD")
