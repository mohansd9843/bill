from rest_framework import status, permissions, viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Folio, FolioItem
from .serializers import FolioSerializer, FolioItemSerializer

class FolioViewSet(viewsets.ModelViewSet):
    queryset = Folio.objects.all()
    serializer_class = FolioSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/folios/
    def list(self, request):
        folios = self.get_queryset()
        serializer = self.get_serializer(folios, many=True)
        return Response(serializer.data)
    
    # POST /api/folios/
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class FolioItemViewSet(viewsets.ModelViewSet):
    queryset = FolioItem.objects.all()
    serializer_class = FolioItemSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    # GET /api/folios/{id}/items/
    def list(self, request, folio_pk=None):
        items = self.get_queryset().filter(folio_id=folio_pk)
        serializer = self.get_serializer(items, many=True)
        return Response(serializer.data)
    
    # POST /api/folios/{id}/items/
    def create(self, request, folio_pk=None):
        request.data['folio'] = folio_pk
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)