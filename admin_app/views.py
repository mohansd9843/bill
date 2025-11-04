from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from .models import Tax, PaymentMethodConfig, PayPalConfig, RazorpayConfig
from .serializers import TaxSerializer, PaymentMethodConfigSerializer, PayPalConfigSerializer, RazorpayConfigSerializer

class TaxViewSet(viewsets.ModelViewSet):
    queryset = Tax.objects.all()
    serializer_class = TaxSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/config/taxes/
    def list(self, request):
        taxes = self.get_queryset()
        serializer = self.get_serializer(taxes, many=True)
        return Response(serializer.data)
    
    # POST /api/config/taxes/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PaymentMethodConfigViewSet(viewsets.ModelViewSet):
    queryset = PaymentMethodConfig.objects.all()
    serializer_class = PaymentMethodConfigSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/config/payment-methods/
    def list(self, request):
        methods = self.get_queryset()
        serializer = self.get_serializer(methods, many=True)
        return Response(serializer.data)
    
    # POST /api/config/payment-methods/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PayPalConfigViewSet(viewsets.ModelViewSet):
    queryset = PayPalConfig.objects.all()
    serializer_class = PayPalConfigSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/config/paypal/
    def list(self, request):
        configs = self.get_queryset()
        serializer = self.get_serializer(configs, many=True)
        return Response(serializer.data)
    
    # POST /api/config/paypal/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # PUT /api/config/paypal/{id}/
    def update(self, request, pk=None):
        try:
            config = self.get_queryset().get(pk=pk)
        except PayPalConfig.DoesNotExist:
            return Response({"detail": "PayPal configuration not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = self.get_serializer(config, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class RazorpayConfigViewSet(viewsets.ModelViewSet):
    queryset = RazorpayConfig.objects.all()
    serializer_class = RazorpayConfigSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/config/razorpay/
    def list(self, request):
        configs = self.get_queryset()
        serializer = self.get_serializer(configs, many=True)
        return Response(serializer.data)
    
    # POST /api/config/razorpay/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # PUT /api/config/razorpay/{id}/
    def update(self, request, pk=None):
        try:
            config = self.get_queryset().get(pk=pk)
        except RazorpayConfig.DoesNotExist:
            return Response({"detail": "Razorpay configuration not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = self.get_serializer(config, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)