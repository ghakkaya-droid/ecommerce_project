from django.db import models
from django.contrib.auth.models import User
from products.models import Product

# Create your models here.

class Order (models.Model):
    customer = models.ForeignKey(User,on_delete=models.CASCADE)
    status = models.CharField(max_length=50,default='pending')
    shipping_address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.username}"

    def get_total_price(self):
        return sum(item.price * item.quantity for item in self.orderitem_set.all())

class Order_Item (models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"
