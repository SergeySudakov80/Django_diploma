from django.views.generic import ListView, DetailView
from rest_framework.generics import ListCreateAPIView, ListAPIView, RetrieveAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from .models import Product, ProductImages, Category, Tag
from .filters import ProductFilter
from rest_framework import filters

from .serializers import (
    ProductSerializer,
    ProductImageSerializer,
    ProductReviesSerializer,
    CategorySerializer,
    TagSerializer,
    PopularProductSerializer,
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
    def get(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        current_page = request.query_params['currentPage']
        serializer = ProductSerializer(instance=queryset, many=True)
        return Response({'items': serializer.data, "currentPage": int(current_page), "lastPage": 10})

class ProductImageViewSet(ModelViewSet):
    queryset = ProductImages.objects.all()
    serializer_class = ProductImageSerializer

class CategoryProduct(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    def get(self, request, *args, **kwargs):
        categorys = Category.objects.all()
        serializer = CategorySerializer(instance=categorys, many=True)
        return Response(serializer.data)
class PopularAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = PopularProductSerializer
    def get(self, request, *args, **kwargs):
        popular = Product.objects.all()
        serializer = PopularProductSerializer(instance=popular, many=True)
        return Response(serializer.data)
class ProductDetailAPIView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    def get(self, request, *args, **kwargs):
        product = Product.objects.filter(id=kwargs['id'])
        serializer = ProductSerializer(instance=product, many=True)
        return Response(serializer.data[0])

class TagsAPIView(ListAPIView):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    def get(self, request, *args, **kwargs):
        tags = Tag.objects.all()
        return Response(tags.values())

