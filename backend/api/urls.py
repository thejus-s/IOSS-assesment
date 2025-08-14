from django.urls import path,include
from . import views

urlpatterns = [
    path('shorten/', views.create_short_url, name='create_short_url'),
]
