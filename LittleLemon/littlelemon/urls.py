from django.contrib import admin
from django.urls import path, include

from restaurant import views as restaurant_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', restaurant_views.index, name='home'),
    path('restaurant/', include('restaurant.urls')),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.authtoken')),
]
