from django.contrib import admin
from django.urls import path,include
from api import views as api_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('', include('api.urls')),
    path('<str:code>/', api_views.redirect_short_url, name='redirect_short_url')
]