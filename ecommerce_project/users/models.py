from django.db import models
from django.contrib.auth.models import User

# Create your models here.
# Additional user informations model.

class UserProfile(models.Model):
    USER_TYPE_CHOICES = [
        ('staff','Staff'),
        ('vendor','Vendor'),
        ('client','Client'),
    ]

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20,choices=USER_TYPE_CHOICES,default='client')
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_courier = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

# Model for vendor database. 
class Company(models.Model):
    name = models.CharField(max_length=50)
    tax_number = models.CharField(max_length=20,unique=True)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

# Model for the users who attanded to a vendor
class CompanyMembership(models.Model):
    ROLE_CHOICES = [
        ('owner','Owner'),
        ('manager','Manager'),
        ('sales_rep','Sales Representative'),
        ('employee','Employee'),
    ]
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='company_memberships'
        )
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name='memberships'
        )
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default='employee')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints =  [
            models.UniqueConstraint(fields=['user','company'],name='unique_user_company')
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.company.name} ({self.role})"

# client staus 
class ClientMembership(models.Model):
    CLIENT_STATUS_CHOICES = [
        ('normal','Normal'),
        ('prime','Prime'),
        ('vip','VIP'),
        ('cip','CIP'),
    ]

    user = models.OneToOneField(User,on_delete=models.CASCADE)
    status = models.CharField(
        max_length=20,
        choices=CLIENT_STATUS_CHOICES,
        default='normal'
        )

    def __str__(self):
        return f"{self.user.username} - {self.status}"

# Vendor Application Review Workflow

class VendorApplication(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='vendor_applications'
        )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    # Başfuru zamanında oluşturulma zamanı
    created_at = models.DateTimeField(auto_now_add=True)

    # İnceleyen kişi
    reviewed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reviewed_vendor_applications'
    )

    # inceleme zamanı
    reviewed_at = models.DateTimeField(null=True,blank=True)

    # reddedilirse sebep
    rejection_reason = models.TextField(null=True,blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.status}"

class CompanyRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.ForeignKey(User,on_delete=models.CASCADE)
    company_name = models.CharField(max_length=255,unique=True)
    tax_number = models.CharField(max_length=50)
    address = models.TextField(max_length=250)

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company_name} - {self.status}"
