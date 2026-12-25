
from product import Product
from product_manager import ProductManager


manager = ProductManager()

manager.add_product(Product("Laptop Pro", 80000, 2))
manager.add_product(Product("Mis", 2000, 8))
manager.add_product(Product("Tastatura", 5000, 5))
manager.add_product(Product("Monitor", 25000, 4))
