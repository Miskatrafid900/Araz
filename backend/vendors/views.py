from django.db.models import Count
from rest_framework import generics, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from accounts.permissions import IsAdmin, IsVendor
from config.notifications import notify

from .models import VendorProfile
from .serializers import AdminVendorSerializer, VendorProfileSerializer


class MyVendorProfileView(generics.RetrieveUpdateAPIView):
    """GET/PATCH /api/vendor/profile/ — the vendor's own storefront settings."""

    permission_classes = [IsVendor]
    serializer_class = VendorProfileSerializer

    def get_object(self):
        return (
            VendorProfile.objects
            .annotate(product_count=Count('products'))
            .get(pk=self.request.user.vendor_profile.pk)
        )


class AdminVendorViewSet(viewsets.ReadOnlyModelViewSet):
    """Admin vendor queue + approve/reject actions."""

    permission_classes = [IsAdmin]
    serializer_class = AdminVendorSerializer
    filterset_fields = ['verification_status']
    search_fields = ['business_name', 'user__email']

    def get_queryset(self):
        return VendorProfile.objects.select_related('user').all()

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        vendor = self.get_object()
        vendor.verification_status = VendorProfile.Verification.APPROVED
        vendor.save(update_fields=['verification_status', 'updated_at'])
        notify(
            vendor.user.email,
            'Your Araz store is approved',
            f'Good news — "{vendor.business_name}" has been approved. '
            'You can now list products and receive orders.',
        )
        return Response(self.get_serializer(vendor).data)

    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        vendor = self.get_object()
        vendor.verification_status = VendorProfile.Verification.REJECTED
        vendor.save(update_fields=['verification_status', 'updated_at'])
        reason = request.data.get('reason', '')
        notify(
            vendor.user.email,
            'Update on your Araz store application',
            f'Your application for "{vendor.business_name}" was not approved. '
            + (f'Reason: {reason}' if reason else 'Please contact support for details.'),
        )
        return Response(self.get_serializer(vendor).data)
