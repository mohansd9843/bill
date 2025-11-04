from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DiscountViewSet, CorporateViewSet

router = DefaultRouter()
router.register(r'', DiscountViewSet)
router.register(r'corporates', CorporateViewSet)

urlpatterns = [
    path('', include(router.urls)),
]