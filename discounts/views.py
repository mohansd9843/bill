from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Discount, Corporate
from .serializers import DiscountSerializer, CorporateSerializer

class DiscountViewSet(viewsets.ModelViewSet):
    queryset = Discount.objects.all()
    serializer_class = DiscountSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/discounts/
    def list(self, request):
        discounts = self.get_queryset()
        serializer = self.get_serializer(discounts, many=True)
        return Response(serializer.data)
    
    # POST /api/discounts/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class CorporateViewSet(viewsets.ModelViewSet):
    queryset = Corporate.objects.all()
    serializer_class = CorporateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/corporates/
    def list(self, request):
        corporates = self.get_queryset()
        serializer = self.get_serializer(corporates, many=True)
        return Response(serializer.data)
    
    # POST /api/corporates/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # GET /api/corporates/{id}/invoices/
    @action(detail=True, methods=['get'])
    def invoices(self, request, pk=None):
        try:
            corporate = self.get_queryset().get(pk=pk)
        except Corporate.DoesNotExist as e:
            return Response({"detail": str(e)}, status=status.HTTP_404_NOT_FOUND)
        
        # This would list invoices for a corporate account in a real implementation
        return Response({"detail": "Corporate invoices would be listed here"})