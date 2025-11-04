from rest_framework import serializers
from .models import Discount, Corporate

class DiscountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discount
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class CorporateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Corporate
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']