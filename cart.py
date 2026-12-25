from product import Product

class Cart:
    def __init__(self):
        self.cart_items = []
        
    def add_to_cart(self, product):
        cart_product = Product(product.name, product.price, 1)
        self.cart_items.append(cart_product)
        
    def calculate_total(self):
        total = 0
        
        for product in self.cart_items:
            total += product.price * product.quantity
            
            return total
        
    def display_cart(self):
        for product in self.cart_items:
            product.display_info()