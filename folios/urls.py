from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FolioViewSet, FolioItemViewSet

router = DefaultRouter()
router.register(r'', FolioViewSet)

# Nested router for folio items
folio_item_router = DefaultRouter()
folio_item_router.register(r'items', FolioItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('<int:folio_pk>/', include(folio_item_router.urls)),
]