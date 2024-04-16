from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, ProductImageViewSet
app_name = 'shopapp'

# routers = DefaultRouter()
# routers.register('products', ProductViewSet)
# routers.register('images', ProductImageViewSet)


urlpatterns = [
    #path('', include(routers.urls)),
    ]