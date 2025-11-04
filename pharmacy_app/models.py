from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
import random
import string


class Medicine(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    quantity = models.IntegerField(validators=[MinValueValidator(0)])
    uses = models.TextField()
    company_name = models.CharField(max_length=200)
    mfg_date = models.DateField()
    expiry_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = "Medicines"

    def __str__(self):
        return f"{self.name} - {self.company_name}"

    def is_expired(self):
        from datetime import date
        return self.expiry_date < date.today()


class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cnic = models.CharField(max_length=13, unique=True)
    contact = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['user__username']

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.user.username})"

    @staticmethod
    def generate_username(name):
        """Generate a username based on the employee name"""
        parts = name.split()
        if len(parts) > 1:
            # Get first 3 letters after space
            base = parts[-1][:3].lower()
        else:
            base = name[:3].lower()
        
        # Generate random 3-digit number
        number = str(random.randint(1, 999))
        return base + number


class Sale(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.IntegerField(validators=[MinValueValidator(1)])
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    sold_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    sale_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-sale_date']

    def __str__(self):
        return f"{self.medicine.name} - {self.quantity} units - {self.sale_date.strftime('%Y-%m-%d %H:%M')}"

    def save(self, *args, **kwargs):
        # Calculate total price
        if not self.total_price:
            self.total_price = self.quantity * self.medicine.price
        super().save(*args, **kwargs)
