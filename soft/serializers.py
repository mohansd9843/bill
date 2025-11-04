from django.contrib.auth.models import User
from rest_framework import serializers
from .models import (
    Reservation, Corporate, Discount, Tax, PaymentMethod, 
    Folio, FolioItem, Invoice, Payment, CreditNote, DebitNote
)

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'is_staff', 'is_active']
        read_only_fields = ['id', 'is_staff', 'is_active']

class ReservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reservation
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class CorporateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Corporate
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class DiscountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discount
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class TaxSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tax
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class PaymentMethodSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMethod
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class FolioItemSerializer(serializers.ModelSerializer):
    total_amount = serializers.ReadOnlyField()
    
    class Meta:
        model = FolioItem
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at', 'total_amount']

class FolioSerializer(serializers.ModelSerializer):
    items = FolioItemSerializer(many=True, read_only=True)
    
    class Meta:
        model = Folio
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class CreditNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreditNote
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']

class DebitNoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = DebitNote
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']