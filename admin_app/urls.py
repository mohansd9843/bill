from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaxViewSet, PaymentMethodConfigViewSet, PayPalConfigViewSet, RazorpayConfigViewSet

router = DefaultRouter()
router.register(r'taxes', TaxViewSet)
router.register(r'payment-methods', PaymentMethodConfigViewSet)
router.register(r'paypal', PayPalConfigViewSet)
router.register(r'razorpay', RazorpayConfigViewSet)

urlpatterns = [
    path('', include(router.urls)),
]