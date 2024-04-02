from rest_framework.generics import GenericAPIView, ListCreateAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.mixins import ListModelMixin
from rest_framework.viewsets import ModelViewSet
from .models import Product, ProductImages, Category
from .serializers import (
    ProductSerializer,
    ProductImageSerializer,
    ProductReviesSerializer,
    #CategorySerializer,
)
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, )
    filter_backends = [
        SearchFilter,
        DjangoFilterBackend,
        OrderingFilter,
    ]
    search_fields = ['title', 'description']
    filterset_fields = [
        'title',
        'price',
        'rating',
    ]
    ordering_fields = [
        'title',
        'price',
        'rating',
    ]
class ProductImageViewSet(ModelViewSet):
    queryset = ProductImages.objects.all()
    serializer_class = ProductImageSerializer

# class CategoryViewSet(ModelViewSet):
#     queryset = Category
#     serializer_class = CategorySerializer

