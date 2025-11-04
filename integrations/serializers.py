from rest_framework import serializers

class PayPalCreatePaymentSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, help_text="Payment amount (e.g., 150.00)")
    currency = serializers.CharField(max_length=3, default="USD", help_text="Currency code (e.g., USD)")
    description = serializers.CharField(max_length=255, default="Hotel Payment", help_text="Payment description")
    invoice_id = serializers.CharField(max_length=100, required=False, help_text="Invoice ID (optional)")
    return_url = serializers.URLField(help_text="URL to redirect after successful payment")
    cancel_url = serializers.URLField(help_text="URL to redirect if payment is cancelled")

class PayPalExecutePaymentSerializer(serializers.Serializer):
    payment_id = serializers.CharField(max_length=100, help_text="PayPal payment ID")
    payer_id = serializers.CharField(max_length=100, help_text="PayPal payer ID")

class PayPalWebhookSerializer(serializers.Serializer):
    event_type = serializers.CharField(max_length=100, help_text="PayPal event type")
    resource = serializers.DictField(help_text="PayPal webhook resource data")


class RazorpayCreatePaymentSerializer(serializers.Serializer):
    amount = serializers.DecimalField(max_digits=10, decimal_places=2, help_text="Payment amount (e.g., 150.00)")
    currency = serializers.CharField(max_length=3, default="INR", help_text="Currency code (e.g., INR)")
    description = serializers.CharField(max_length=255, default="Hotel Payment", help_text="Payment description")
    invoice_id = serializers.CharField(max_length=100, required=False, help_text="Invoice ID (optional)")
    customer_name = serializers.CharField(max_length=100, required=False, help_text="Customer name")
    customer_email = serializers.EmailField(required=False, help_text="Customer email")
    customer_contact = serializers.CharField(max_length=15, required=False, help_text="Customer contact number")

class RazorpayVerifyPaymentSerializer(serializers.Serializer):
    razorpay_order_id = serializers.CharField(max_length=100, help_text="Razorpay order ID")
    razorpay_payment_id = serializers.CharField(max_length=100, help_text="Razorpay payment ID")
    razorpay_signature = serializers.CharField(max_length=255, help_text="Razorpay signature")