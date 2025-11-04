from rest_framework import serializers
from .models import Folio, FolioItem

class FolioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Folio
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at', 'closed_at')

class FolioItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FolioItem
        fields = '__all__'
        read_only_fields = ('created_at', 'updated_at')