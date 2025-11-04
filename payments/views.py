from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Payment, PaymentMethod
from .serializers import PaymentSerializer, PaymentMethodSerializer

class PaymentMethodViewSet(viewsets.ModelViewSet):
    queryset = PaymentMethod.objects.all()
    serializer_class = PaymentMethodSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/payments/methods/
    def list(self, request):
        methods = self.get_queryset()
        serializer = self.get_serializer(methods, many=True)
        return Response(serializer.data)
    
    # POST /api/payments/methods/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/payments/
    def list(self, request):
        payments = self.get_queryset()
        serializer = self.get_serializer(payments, many=True)
        return Response(serializer.data)
    
    # POST /api/payments/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # GET /api/payments/{id}/
    def retrieve(self, request, pk=None):
        try:
            payment = self.get_queryset().get(pk=pk)
        except Payment.DoesNotExist:
            return Response({"detail": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = self.get_serializer(payment)
        return Response(serializer.data)
    
    # POST /api/payments/{id}/refund/
    @action(detail=True, methods=['post'])
    def refund(self, request, pk=None):
        try:
            payment = self.get_queryset().get(pk=pk)
        except Payment.DoesNotExist:
            return Response({"detail": "Payment not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # This would process a refund in a real implementation
        return Response({"detail": "Refund processing would be implemented here"})
    
    # POST /api/payments/paypal/
    @action(detail=False, methods=['post'], url_path='paypal')
    def paypal_payment(self, request):
        """
        Create a PayPal payment record in our system
        This is for tracking PayPal payments that are processed through the integrations app
        """
        # Validate required fields
        required_fields = ['invoice', 'amount', 'transaction_id', 'payment_date']
        for field in required_fields:
            if field not in request.data:
                return Response({
                    "detail": f"Missing required field: {field}"
                }, status=status.HTTP_400_BAD_REQUEST)
        
        # Get or create PayPal payment method
        paypal_method, created = PaymentMethod.objects.get_or_create(
            method_type='paypal',
            defaults={
                'name': 'PayPal',
                'is_active': True
            }
        )
        
        # Prepare payment data
        payment_data = request.data.copy()
        payment_data['payment_method'] = paypal_method.id
        payment_data['status'] = 'completed'  # Assume completed since it's being recorded
        
        # Create serializer with the data
        serializer = self.get_serializer(data=payment_data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # POST /api/payments/razorpay/
    @action(detail=False, methods=['post'], url_path='razorpay')
    def razorpay_payment(self, request):
        """
        Create a Razorpay payment record in our system
        This is for tracking Razorpay payments that are processed through the integrations app
        """
        # Validate required fields
        required_fields = ['invoice', 'amount', 'transaction_id', 'payment_date']
        for field in required_fields:
            if field not in request.data:
                return Response({
                    "detail": f"Missing required field: {field}"
                }, status=status.HTTP_400_BAD_REQUEST)
        
        # Get or create Razorpay payment method
        razorpay_method, created = PaymentMethod.objects.get_or_create(
            method_type='razorpay',
            defaults={
                'name': 'Razorpay',
                'is_active': True
            }
        )
        
        # Prepare payment data
        payment_data = request.data.copy()
        payment_data['payment_method'] = razorpay_method.id
        payment_data['status'] = 'completed'  # Assume completed since it's being recorded
        
        # Create serializer with the data
        serializer = self.get_serializer(data=payment_data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)