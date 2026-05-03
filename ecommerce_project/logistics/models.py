from django.db import models
from orders.models import Order
from django.contrib.auth.models import User

# Create your models here.

class Logistics (models.Model):
    status_choices=[
        ('pending','Pending'),
        ('shipped','Shipped'),
        ('delivered','Delivered'),
    ]
    
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    courier = models.ForeignKey(User,null=True,blank=True,on_delete=models.SET_NULL)
    tracking_number = models.CharField(max_length=20,unique=True)
    status = models.CharField(max_length=20,choices=status_choices,default='pending')
    shipped_at = models.DateTimeField(auto_now_add=True)
    delivered_at = models.DateTimeField(null=True,blank=True)

    def __str__(self):
        return f"Order No: {self.order} / Track_No: {self.tracking_number} / Courier: {self.courier.username if self.courier else 'Courier will be assigned ASAP'}"