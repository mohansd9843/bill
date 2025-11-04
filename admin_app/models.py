from django.db import models

class Tax(models.Model):
    name = models.CharField(max_length=100)
    rate = models.DecimalField(max_digits=5, decimal_places=2)  # Percentage rate (e.g., 10.5 for 10.5%)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.rate}%)"

class PaymentMethodConfig(models.Model):
    METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('bank_transfer', 'Bank Transfer'),
        ('mobile_payment', 'Mobile Payment'),
        ('paypal', 'PayPal'),  # Added PayPal as a payment method
        ('razorpay', 'Razorpay'),  # Added Razorpay as a payment method
    ]
    
    name = models.CharField(max_length=50)
    method_type = models.CharField(max_length=20, choices=METHOD_CHOICES)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return str(self.name)

class PayPalConfig(models.Model):
    """
    Configuration for PayPal integration
    """
    client_id = models.CharField(max_length=255)
    client_secret = models.CharField(max_length=255)
    mode = models.CharField(max_length=10, choices=[('sandbox', 'Sandbox'), ('live', 'Live')], default='sandbox')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"PayPal Config ({self.mode})"


class RazorpayConfig(models.Model):
    """
    Configuration for Razorpay integration
    """
    key_id = models.CharField(max_length=255)
    key_secret = models.CharField(max_length=255)
    mode = models.CharField(max_length=10, choices=[('test', 'Test'), ('live', 'Live')], default='test')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Razorpay Config ({self.mode})"