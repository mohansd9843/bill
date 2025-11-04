from rest_framework import serializers
from .models import Tax, PaymentMethodConfig, PayPalConfig, RazorpayConfig

class TaxSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tax
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class PaymentMethodConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = PaymentMethodConfig
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

class PayPalConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = PayPalConfig
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
        
    def to_representation(self, instance):
        # Don't expose sensitive information like client_secret
        representation = super().to_representation(instance)
        representation.pop('client_secret', None)
        return representation

class RazorpayConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = RazorpayConfig
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
        
    def to_representation(self, instance):
        # Don't expose sensitive information like key_secret
        representation = super().to_representation(instance)
        representation.pop('key_secret', None)
        return representation