"""Root URL configuration for the Araz marketplace API."""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from accounts.urls import admin_urlpatterns as accounts_admin_urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/', include(accounts_admin_urls)),   # /api/admin/users/...
    path('api/', include('vendors.urls')),        # /api/vendor/profile/, /api/admin/vendors/...
    path('api/', include('catalog.urls')),        # /api/catalog/..., /api/vendor/products/
]

# Serve uploaded media in development.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
