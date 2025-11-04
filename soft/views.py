from django.contrib.auth.models import User
from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .serializers import (
    UserSerializer, ReservationSerializer, CorporateSerializer, 
    DiscountSerializer, TaxSerializer, PaymentMethodSerializer,
    FolioSerializer, FolioItemSerializer, InvoiceSerializer, 
    PaymentSerializer, CreditNoteSerializer, DebitNoteSerializer
)
from .models import (
    Reservation, Corporate, Discount, Tax, PaymentMethod,
    Folio, FolioItem, Invoice, Payment, CreditNote, DebitNote
)

class IsAdmin(permissions.BasePermission):
    """Allow access only to admin users"""
    def has_permission(self, request, view):
        return request.user and request.user.is_staff


class UserViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    # GET /api/users/
    def list(self, request):
        if not request.user.is_staff:
            return Response({"detail": "Not authorized"}, status=status.HTTP_403_FORBIDDEN)
        users = User.objects.all()
        serializer = UserSerializer(users, many=True)
        return Response(serializer.data)

    # POST /api/users/
    def create(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            user = User.objects.create_user(
                username=request.data['username'],
                email=request.data.get('email', ''),
                password=request.data.get('password', '1234'),
            )
            return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # PUT /api/users/{id}/
    def update(self, request, pk=None):
        try:
            user = User.objects.get(pk=pk)
        except User.DoesNotExist:
            return Response({"detail": "User not found"}, status=status.HTTP_404_NOT_FOUND)

        if not (request.user.is_staff or request.user == user):
            return Response({"detail": "Not authorized"}, status=status.HTTP_403_FORBIDDEN)

        serializer = UserSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/reservations/
    def list(self, request):
        reservations = self.get_queryset()
        serializer = self.get_serializer(reservations, many=True)
        return Response(serializer.data)
    
    # POST /api/reservations/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FolioViewSet(viewsets.ModelViewSet):
    queryset = Folio.objects.all()
    serializer_class = FolioSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # POST /api/folios/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # GET /api/folios/{id}/
    def retrieve(self, request, pk=None):
        try:
            folio = self.get_queryset().get(pk=pk)
        except Folio.DoesNotExist:
            return Response({"detail": "Folio not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = self.get_serializer(folio)
        return Response(serializer.data)
    
    # POST /api/folios/{id}/items/
    @action(detail=True, methods=['post'])
    def add_item(self, request, pk=None):
        try:
            folio = self.get_queryset().get(pk=pk)
        except Folio.DoesNotExist:
            return Response({"detail": "Folio not found"}, status=status.HTTP_404_NOT_FOUND)
        
        # Add folio to the request data
        request.data['folio'] = folio.id
        
        serializer = FolioItemSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    # PUT /api/folios/{id}/items/{itemId}/
    @action(detail=True, methods=['put'], url_path='items/(?P<item_id>[^/.]+)')
    def update_item(self, request, pk=None, item_id=None):
        try:
            folio = self.get_queryset().get(pk=pk)
            item = FolioItem.objects.get(pk=item_id, folio=folio)
        except (Folio.DoesNotExist, FolioItem.DoesNotExist):
            return Response({"detail": "Folio or item not found"}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = FolioItemSerializer(item, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)