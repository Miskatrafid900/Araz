from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import AdminVendorViewSet, MyVendorProfileView

router = DefaultRouter()
router.register('admin/vendors', AdminVendorViewSet, basename='admin-vendor')

urlpatterns = [
    path('vendor/profile/', MyVendorProfileView.as_view(), name='vendor-profile'),
    *router.urls,
]
