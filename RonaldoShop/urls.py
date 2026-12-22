from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from catalog.views import index, account, orders

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('catalog/', include('catalog.urls')),
    path('cart/', include('cart.urls')),
    path('account/', account, name='account'),
    path('orders/', orders, name='orders'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)