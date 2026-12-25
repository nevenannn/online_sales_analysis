import random

from product import Product
from product_manager import ProductManager
from cart import Cart


manager = ProductManager()

manager.add_product(Product("Laptop Pro", 80000, 2))
manager.add_product(Product("Mis", 2000, 8))
manager.add_product(Product("Tastatura", 5000, 5))
manager.add_product(Product("Monitor", 25000, 4))

cart = Cart()

selected_products = random.sample(manager.products, 3)

for product in selected_products:
    cart.add_to_cart(product)

print("\n--- Sadrzaj korpe ---")
cart.display_cart()

print(f"Ukupno za naplatu: {cart.calculate_total():.2f} RSD")
