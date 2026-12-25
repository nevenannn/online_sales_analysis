from product import Product
from product_manager import ProductManager

manager = ProductManager()

manager.add_product(Product("Laptop", 80000, 3))
manager.add_product(Product("Mis", 2000, 10))
manager.add_product(Product("Tastatura", 5000, 5))
manager.add_product(Product("Monitor", 25000, 4))

manager.display_products()

print(f"Ukupna vrednost inventara: {manager.calculate_total_value():.2f} RSD")
