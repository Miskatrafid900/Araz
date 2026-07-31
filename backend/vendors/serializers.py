from rest_framework import serializers

from .models import VendorProfile


class VendorProfileSerializer(serializers.ModelSerializer):
    """Vendor's own editable storefront settings."""

    email = serializers.EmailField(source='user.email', read_only=True)
    product_count = serializers.IntegerField(read_only=True, required=False)

    class Meta:
        model = VendorProfile
        fields = (
            'id', 'email', 'business_name', 'description', 'verification_status',
            'shipping_rate', 'return_policy', 'badge_level', 'avg_rating',
            'rating_count', 'product_count', 'created_at',
        )
        read_only_fields = (
            'verification_status', 'badge_level', 'avg_rating', 'rating_count',
            'created_at',
        )


class AdminVendorSerializer(serializers.ModelSerializer):
    """Admin view of a vendor application / account."""

    email = serializers.EmailField(source='user.email', read_only=True)
    owner_name = serializers.SerializerMethodField()
    is_banned = serializers.BooleanField(source='user.is_banned', read_only=True)
    user_id = serializers.IntegerField(source='user.id', read_only=True)

    class Meta:
        model = VendorProfile
        fields = (
            'id', 'user_id', 'email', 'owner_name', 'business_name', 'description',
            'verification_status', 'shipping_rate', 'return_policy', 'avg_rating',
            'is_banned', 'created_at',
        )

    def get_owner_name(self, obj):
        return f'{obj.user.first_name} {obj.user.last_name}'.strip() or obj.user.email
