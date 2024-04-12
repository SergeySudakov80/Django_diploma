from rest_framework.generics import GenericAPIView, ListCreateAPIView, ListAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.mixins import ListModelMixin
from rest_framework.viewsets import ModelViewSet
from .models import Product, ProductImages, Category
from .filters import ProductFilter
from rest_framework import filters

from .serializers import (
    ProductSerializer,
    ProductImageSerializer,
    ProductReviesSerializer,
    #CategorySerializer,
)
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

class MyPagination(PageNumberPagination):
    page_size = 1
    page_size_query_param = 'page_size'
    max_page_size = 1
class CatalogAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = (DjangoFilterBackend,)
    filterset_class = ProductFilter
    # pagination_class = MyPagination


class ProductImageViewSet(ModelViewSet):
    queryset = ProductImages.objects.all()
    serializer_class = ProductImageSerializer

# class CategoryViewSet(ModelViewSet):
#     queryset = Category
#     serializer_class = CategorySerializer

