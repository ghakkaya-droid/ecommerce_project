from django.db import models
from django.contrib.auth.models import User
from users.models import Company

# Create your models here.

class Store (models.Model):
    company = models.ForeignKey(Company,on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    description = models.TextField()
    logo = models.ImageField(upload_to='store_logos/',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['company','name'],
                name = 'unique_store_per_company'
            )
        ]

    def __str__(self):
        return self.name

class Catalog (models.Model):
    name = models.CharField(max_length=50)
    parent = models.ForeignKey(
        'self',
        null= True,
        blank= True,
        related_name='children',
        on_delete=models.CASCADE
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Product (models.Model):
    
    gender_choice =[
        ('no_gender','No Gender'),
        ('baby','Baby'),
        ('boy','Child_Boy'),
        ('girl','Child_Girl'),
        ('man','Man'),
        ('women','Women')
    ]

    age_choice =[
        ('no_age','No Age Group'),
        ('under_5','Under five'),
        ('range5to12','Range 5 to 12'),
        ('range12to18','Range 12 to 18'),
        ('range18to25','Range 18 to 25'),
        ('range25to35','Range 25 to 35'),
        ('range35to55','Range 35 to 55'),
        ('over55','Over 55'),
    ]
    
    store = models.ForeignKey(Store,on_delete=models.CASCADE)
    catalog = models.ForeignKey(Catalog,on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    stock = models.DecimalField(max_digits=10,decimal_places=4)
    image = models.ImageField(upload_to='product_pic/')
    gender = models.CharField(max_length=20,choices=gender_choice,null=True,blank=True)
    age_group = models.CharField(max_length=20,choices=age_choice,null=True,blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

# Catalog for Vendors
class VendorCatalog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="vendor_catalogs"
    )

    name = models.CharField(max_length=255)

    parent = models.ForeignKey(
        "self",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="children"
    )

    global_catalog = models.ForeignKey(
        "Catalog",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("user", "name", "parent")

    def __str__(self):

        if self.parent:
            return f"{self.parent.name} → {self.name}"

        return self.name