from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from .models import Guest, Reservation
from .serializers import GuestSerializer, ReservationSerializer

class GuestViewSet(viewsets.ModelViewSet):
    queryset = Guest.objects.all()
    serializer_class = GuestSerializer
    permission_classes = [permissions.IsAuthenticated]

class ReservationViewSet(viewsets.ModelViewSet):
    queryset = Reservation.objects.all()
    serializer_class = ReservationSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @swagger_auto_schema(
        method='post',
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['guest', 'room_number', 'check_in_date', 'check_out_date'],
            properties={
                'guest': openapi.Schema(type=openapi.TYPE_INTEGER, description='ID of the guest'),
                'room_number': openapi.Schema(type=openapi.TYPE_STRING, description='Room number'),
                'check_in_date': openapi.Schema(type=openapi.TYPE_STRING, format=openapi.FORMAT_DATETIME, description='Check-in date and time'),
                'check_out_date': openapi.Schema(type=openapi.TYPE_STRING, format=openapi.FORMAT_DATETIME, description='Check-out date and time'),
                'status': openapi.Schema(type=openapi.TYPE_STRING, description='Reservation status', enum=['confirmed', 'checked_in', 'checked_out', 'cancelled']),
            },
        ),
        responses={
            201: ReservationSerializer,
            400: 'Bad Request',
            404: 'Guest Not Found'
        }
    )
    @action(detail=False, methods=['post'], url_path='create-reservation')
    def create_reservation(self, request):
        # Extract guest ID from request data
        guest_id = request.data.get('guest')
        
        if not guest_id:
            return Response(
                {"error": "Guest ID is required"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Verify guest exists
            guest = Guest.objects.get(id=guest_id)
        except Guest.DoesNotExist:
            return Response(
                {"error": f"Guest with ID {guest_id} does not exist"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Create reservation with the provided data
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)