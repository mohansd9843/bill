from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Invoice
from .serializers import InvoiceSerializer

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.all()
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/invoices/
    def list(self, request):
        invoices = self.get_queryset()
        serializer = self.get_serializer(invoices, many=True)
        return Response(serializer.data)
    
    # POST /api/invoices/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # GET /api/invoices/{id}/
    def retrieve(self, request, pk=None):
        try:
            invoice = self.get_queryset().get(pk=pk)
        except Invoice.DoesNotExist:
            return Response({"detail": "Invoice not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = self.get_serializer(invoice)
        return Response(serializer.data)
    
    # GET /api/invoices/{id}/pdf/
    @action(detail=True, methods=['get'])
    def pdf(self, request, pk=None):
        try:
            invoice = self.get_queryset().get(pk=pk)
        except Invoice.DoesNotExist:
            return Response({"detail": "Invoice not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # This would generate a PDF in a real implementation
        return Response({"detail": "PDF generation would be implemented here"})
    
    # POST /api/invoices/{id}/credit-note/
    @action(detail=True, methods=['post'])
    def credit_note(self, request, pk=None):
        try:
            invoice = self.get_queryset().get(pk=pk)
        except Invoice.DoesNotExist:
            return Response({"detail": "Invoice not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # This would create a credit note in a real implementation
        return Response({"detail": "Credit note creation would be implemented here"})
    
    # POST /api/invoices/{id}/debit-note/
    @action(detail=True, methods=['post'])
    def debit_note(self, request, pk=None):
        try:
            invoice = self.get_queryset().get(pk=pk)
        except Invoice.DoesNotExist:
            return Response({"detail": "Invoice not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # This would create a debit note in a real implementation
        return Response({"detail": "Debit note creation would be implemented here"})