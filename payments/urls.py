from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PaymentViewSet, PaymentMethodViewSet

router = DefaultRouter()
router.register(r'', PaymentViewSet)
router.register(r'methods', PaymentMethodViewSet)

urlpatterns = [
    path('', include(router.urls)),
]