from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db import models
import paypalrestsdk
import razorpay
import hashlib
import hmac
from django.conf import settings
from admin_app.models import PayPalConfig, RazorpayConfig
from payments.models import Payment
from .serializers import PayPalCreatePaymentSerializer, PayPalExecutePaymentSerializer, RazorpayCreatePaymentSerializer, RazorpayVerifyPaymentSerializer
from drf_yasg.utils import swagger_auto_schema

class IntegrationViewSet(viewsets.ViewSet):
    # Adding a dummy queryset to satisfy DRF router requirements
    queryset = models.QuerySet()  # Dummy queryset
    permission_classes = [permissions.IsAuthenticated]
    
    def get_paypal_config(self):
        """Get active PayPal configuration"""
        try:
            config = PayPalConfig.objects.filter(is_active=True).first()
            if not config:
                return None, "No active PayPal configuration found"
            return config, None
        except Exception as e:
            return None, str(e)
    
    def initialize_paypal_sdk(self, config):
        """Initialize PayPal SDK with configuration"""
        try:
            paypalrestsdk.configure({
                "mode": config.mode,  # "sandbox" or "live"
                "client_id": config.client_id,
                "client_secret": config.client_secret
            })
            return True, None
        except Exception as e:
            return False, str(e)
    
    def get_razorpay_config(self):
        """Get active Razorpay configuration"""
        try:
            config = RazorpayConfig.objects.filter(is_active=True).first()
            if not config:
                return None, "No active Razorpay configuration found"
            return config, None
        except Exception as e:
            return None, str(e)
    
    def initialize_razorpay_client(self, config):
        """Initialize Razorpay client with configuration"""
        try:
            client = razorpay.Client(auth=(config.key_id, config.key_secret))
            return client, None
        except Exception as e:
            return None, str(e)
    
    # POST /api/integrations/pms/
    @action(detail=False, methods=['post'])
    def pms(self, request):
        # This would handle reservation/checkout events from PMS in a real implementation
        return Response({"detail": "PMS webhook would be handled here"})
    
    # POST /api/integrations/pos/
    @action(detail=False, methods=['post'])
    def pos(self, request):
        # This would handle F&B charges from POS system in a real implementation
        return Response({"detail": "POS webhook would be handled here"})
    
    # POST /api/integrations/payment-gateway/
    @action(detail=False, methods=['post'])
    def payment_gateway(self, request):
        # This would handle payment status updates in a real implementation
        return Response({"detail": "Payment gateway webhook would be handled here"})
    
    # POST /api/integrations/paypal/create-payment/
    @swagger_auto_schema(
        method='post',
        request_body=PayPalCreatePaymentSerializer,
        responses={
            201: 'Payment created successfully',
            400: 'Bad request',
            500: 'Internal server error'
        }
    )
    @action(detail=False, methods=['post'], url_path='paypal/create-payment')
    def paypal_create_payment(self, request):
        """
        Create a PayPal payment
        
        Creates a PayPal payment and returns the approval URL for customer redirect.
        """
        # Validate request data
        serializer = PayPalCreatePaymentSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        validated_data = serializer.validated_data
        amount = validated_data['amount']
        currency = validated_data.get('currency', 'USD')
        description = validated_data.get('description', 'Hotel Payment')
        invoice_id = validated_data.get('invoice_id')
        return_url = validated_data['return_url']
        cancel_url = validated_data['cancel_url']
        
        # Get PayPal configuration
        config, error = self.get_paypal_config()
        if error:
            return Response({"detail": error}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        # Initialize PayPal SDK
        initialized, error = self.initialize_paypal_sdk(config)
        if error:
            return Response({"detail": f"Failed to initialize PayPal SDK: {error}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        try:
            # Create PayPal payment
            payment = paypalrestsdk.Payment({
                "intent": "sale",
                "payer": {
                    "payment_method": "paypal"
                },
                "transactions": [{
                    "item_list": {
                        "items": [{
                            "name": description,
                            "sku": invoice_id or "hotel_payment",
                            "price": str(amount),
                            "currency": currency,
                            "quantity": 1
                        }]
                    },
                    "amount": {
                        "total": str(amount),
                        "currency": currency
                    },
                    "description": description
                }],
                "redirect_urls": {
                    "return_url": return_url,
                    "cancel_url": cancel_url
                }
            })
            
            if payment.create():
                # Payment created successfully
                return Response({
                    "payment_id": payment.id,
                    "state": payment.state,
                    "approval_url": next((link.href for link in payment.links if link.rel == "approval_url"), None)
                }, status=status.HTTP_201_CREATED)
            else:
                # Payment creation failed
                return Response({
                    "detail": "Failed to create PayPal payment",
                    "error": payment.error
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                "detail": "Error creating PayPal payment",
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    # POST /api/integrations/paypal/execute-payment/
    @swagger_auto_schema(
        method='post',
        request_body=PayPalExecutePaymentSerializer,
        responses={
            200: 'Payment executed successfully',
            400: 'Bad request',
            500: 'Internal server error'
        }
    )
    @action(detail=False, methods=['post'], url_path='paypal/execute-payment')
    def paypal_execute_payment(self, request):
        """
        Execute a PayPal payment after user approval
        
        Executes a PayPal payment after the customer has approved it on PayPal's website.
        """
        # Validate request data
        serializer = PayPalExecutePaymentSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        validated_data = serializer.validated_data
        payment_id = validated_data['payment_id']
        payer_id = validated_data['payer_id']
        
        # Get PayPal configuration
        config, error = self.get_paypal_config()
        if error:
            return Response({"detail": error}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        # Initialize PayPal SDK
        initialized, error = self.initialize_paypal_sdk(config)
        if error:
            return Response({"detail": f"Failed to initialize PayPal SDK: {error}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        try:
            # Get the payment object
            payment = paypalrestsdk.Payment.find(payment_id)
            
            # Execute the payment
            if payment.execute({"payer_id": payer_id}):
                # Payment executed successfully
                return Response({
                    "payment_id": payment.id,
                    "state": payment.state,
                    "transaction_id": payment.transactions[0].related_resources[0].sale.id if payment.transactions else None
                }, status=status.HTTP_200_OK)
            else:
                # Payment execution failed
                return Response({
                    "detail": "Failed to execute PayPal payment",
                    "error": payment.error
                }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                "detail": "Error executing PayPal payment",
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    # POST /api/integrations/paypal/webhook/
    @action(detail=False, methods=['post'], url_path='paypal/webhook')
    def paypal_webhook(self, request):
        """
        Handle PayPal webhook notifications
        
        Handles real-time payment status updates from PayPal.
        """
        # In a real implementation, you would verify the webhook signature
        # and process the notification accordingly
        
        event_type = request.data.get('event_type')
        resource = request.data.get('resource', {})
        
        # Log the webhook event
        print(f"PayPal webhook received: {event_type}")
        
        # Handle different event types
        if event_type == 'PAYMENT.SALE.COMPLETED':
            # Payment completed
            payment_id = resource.get('parent_payment')
            transaction_id = resource.get('id')
            
            # Update payment status in our system
            try:
                # This would update the payment status in our database
                # You would need to map the PayPal payment_id to your internal payment
                print(f"Payment completed: {payment_id}, transaction: {transaction_id}")
            except Exception as e:
                print(f"Error updating payment status: {e}")
        
        elif event_type == 'PAYMENT.SALE.REFUNDED':
            # Payment refunded
            print(f"Payment refunded: {resource}")
        
        # Return success response
        return Response({"status": "success"}, status=status.HTTP_200_OK)
    
    # POST /api/integrations/razorpay/create-order/
    @swagger_auto_schema(
        method='post',
        request_body=RazorpayCreatePaymentSerializer,
        responses={
            201: 'Order created successfully',
            400: 'Bad request',
            500: 'Internal server error'
        }
    )
    @action(detail=False, methods=['post'], url_path='razorpay/create-order')
    def razorpay_create_order(self, request):
        """
        Create a Razorpay order
        
        Creates a Razorpay order and returns the order details for payment processing.
        """
        # Validate request data
        serializer = RazorpayCreatePaymentSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        validated_data = serializer.validated_data
        amount = validated_data['amount']
        currency = validated_data.get('currency', 'INR')
        description = validated_data.get('description', 'Hotel Payment')
        invoice_id = validated_data.get('invoice_id')
        customer_name = validated_data.get('customer_name')
        customer_email = validated_data.get('customer_email')
        customer_contact = validated_data.get('customer_contact')
        
        # Get Razorpay configuration
        config, error = self.get_razorpay_config()
        if error:
            return Response({"detail": error}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        # Initialize Razorpay client
        client, error = self.initialize_razorpay_client(config)
        if error:
            return Response({"detail": f"Failed to initialize Razorpay client: {error}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        try:
            # Create Razorpay order
            # Amount in paise (smallest currency unit), so multiply by 100
            order_data = {
                "amount": int(float(amount) * 100),
                "currency": currency,
                "receipt": invoice_id or f"receipt_{int(float(amount) * 100)}",
                "notes": {
                    "description": description,
                    "invoice_id": invoice_id
                }
            }
            
            # Add customer details if provided
            if customer_name or customer_email or customer_contact:
                order_data["customer"] = {}
                if customer_name:
                    order_data["customer"]["name"] = customer_name
                if customer_email:
                    order_data["customer"]["email"] = customer_email
                if customer_contact:
                    order_data["customer"]["contact"] = customer_contact
            
            order = client.order.create(data=order_data)
            
            # Return order details
            return Response({
                "order_id": order["id"],
                "amount": order["amount"],
                "currency": order["currency"],
                "receipt": order["receipt"]
            }, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response({
                "detail": "Error creating Razorpay order",
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    # POST /api/integrations/razorpay/verify-payment/
    @swagger_auto_schema(
        method='post',
        request_body=RazorpayVerifyPaymentSerializer,
        responses={
            200: 'Payment verified successfully',
            400: 'Bad request',
            500: 'Internal server error'
        }
    )
    @action(detail=False, methods=['post'], url_path='razorpay/verify-payment')
    def razorpay_verify_payment(self, request):
        """
        Verify a Razorpay payment
        
        Verifies a Razorpay payment using the signature provided by Razorpay.
        """
        # Validate request data
        serializer = RazorpayVerifyPaymentSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        validated_data = serializer.validated_data
        razorpay_order_id = validated_data['razorpay_order_id']
        razorpay_payment_id = validated_data['razorpay_payment_id']
        razorpay_signature = validated_data['razorpay_signature']
        
        # Get Razorpay configuration
        config, error = self.get_razorpay_config()
        if error:
            return Response({"detail": error}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        try:
            # Verify the payment signature
            client = razorpay.Client(auth=(config.key_id, config.key_secret))
            
            # Create the signature string
            signature_data = f"{razorpay_order_id}|{razorpay_payment_id}"
            
            # Generate the expected signature
            expected_signature = hmac.new(
                config.key_secret.encode(),
                signature_data.encode(),
                hashlib.sha256
            ).hexdigest()
            
            # Compare signatures
            if hmac.compare_digest(expected_signature, razorpay_signature):
                # Signature verification successful
                return Response({
                    "status": "success",
                    "message": "Payment verified successfully",
                    "order_id": razorpay_order_id,
                    "payment_id": razorpay_payment_id
                }, status=status.HTTP_200_OK)
            else:
                # Signature verification failed
                return Response({
                    "status": "error",
                    "message": "Payment verification failed",
                    "detail": "Invalid signature"
                }, status=status.HTTP_400_BAD_REQUEST)
                
        except Exception as e:
            return Response({
                "detail": "Error verifying Razorpay payment",
                "error": str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    # POST /api/integrations/razorpay/webhook/
    @action(detail=False, methods=['post'], url_path='razorpay/webhook')
    def razorpay_webhook(self, request):
        """
        Handle Razorpay webhook notifications
        
        Handles real-time payment status updates from Razorpay.
        """
        # In a real implementation, you would verify the webhook signature
        # and process the notification accordingly
        
        event = request.data.get('event')
        payload = request.data.get('payload', {})
        
        # Log the webhook event
        print(f"Razorpay webhook received: {event}")
        
        # Handle different event types
        if event == 'payment.captured':
            # Payment captured
            payment_entity = payload.get('payment', {}).get('entity', {})
            payment_id = payment_entity.get('id')
            order_id = payment_entity.get('order_id')
            amount = payment_entity.get('amount')
            
            # Update payment status in our system
            try:
                # This would update the payment status in our database
                # You would need to map the Razorpay payment_id to your internal payment
                print(f"Payment captured: {payment_id}, order: {order_id}, amount: {amount}")
            except Exception as e:
                print(f"Error updating payment status: {e}")
        
        elif event == 'payment.failed':
            # Payment failed
            payment_entity = payload.get('payment', {}).get('entity', {})
            payment_id = payment_entity.get('id')
            order_id = payment_entity.get('order_id')
            error_details = payment_entity.get('error', {})
            
            print(f"Payment failed: {payment_id}, order: {order_id}, error: {error_details}")
        
        # Return success response
        return Response({"status": "success"}, status=status.HTTP_200_OK)