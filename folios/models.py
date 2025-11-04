from django.db import models
from guests.models import Reservation

class Folio(models.Model):
    FOLIO_TYPE_CHOICES = [
        ('reservation', 'Reservation'),
        ('walk_in', 'Walk In'),
    ]
    
    folio_type = models.CharField(max_length=20, choices=FOLIO_TYPE_CHOICES)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, blank=True, null=True)
    guest_name = models.CharField(max_length=100)
    room_number = models.CharField(max_length=10, blank=True, null=True)
    check_in_date = models.DateTimeField()
    check_out_date = models.DateTimeField(blank=True, null=True)
    is_closed = models.BooleanField(default=False)
    closed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Folio for {self.guest_name}"

class FolioItem(models.Model):
    ITEM_TYPE_CHOICES = [
        ('room_charge', 'Room Charge'),
        ('service_charge', 'Service Charge'),
        ('food_beverage', 'Food & Beverage'),
        ('other', 'Other'),
    ]
    
    folio = models.ForeignKey(Folio, on_delete=models.CASCADE, related_name='items')
    item_type = models.CharField(max_length=20, choices=ITEM_TYPE_CHOICES)
    description = models.CharField(max_length=200)
    quantity = models.PositiveIntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.description} - {self.unit_price}"
    
    @property
    def total_amount(self):
        return float(self.quantity) * float(self.unit_price)