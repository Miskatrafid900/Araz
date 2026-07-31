from django.contrib import admin

from .models import VendorProfile


@admin.register(VendorProfile)
class VendorProfileAdmin(admin.ModelAdmin):
    list_display = ('business_name', 'user', 'verification_status', 'avg_rating')
    list_filter = ('verification_status', 'badge_level')
    search_fields = ('business_name', 'user__email')
    autocomplete_fields = ('user',)
