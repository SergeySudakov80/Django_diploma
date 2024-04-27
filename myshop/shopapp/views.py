import random
from django.views.generic import ListView, DetailView
from rest_framework.generics import ListCreateAPIView, ListAPIView, RetrieveAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from .models import Product, ProductImages, Category, Tag, PruductRevies
from .filters import ProductFilter
from users.models import Profile
from .serializers import (
    ProductSerializer,
    ProductDetailsSerializer,
    CatalogSerializer,
    CategorySerializer,
    TagSerializer,
    PopularProductSerializer,
    ReviewsSerializer,
)
from django_filters.rest_framework import DjangoFilterBackend

class MyPagination(PageNumberPagination):
    page_size = 1
    page_size_query_param = 'page_size'
    max_page_size = 1
class CatalogAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = CatalogSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = (DjangoFilterBackend,)
    filterset_class = ProductFilter
    def get(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        #print(queryset)
        current_page = request.query_params['currentPage']
        serializer = CatalogSerializer(instance=queryset, many=True)
        return Response({'items': serializer.data, "currentPage": int(current_page), "lastPage": 10})

class CategoryProduct(ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    def get(self, request, *args, **kwargs):
        categorys = Category.objects.all()
        serializer = CategorySerializer(instance=categorys, many=True)
        return Response(serializer.data)
class BannersAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = PopularProductSerializer
    def get(self, request, *args, **kwargs):
        banners = Product.objects.all()
        serializer = PopularProductSerializer(instance=banners, many=True)
        return Response(random.choices(serializer.data, k=3))
class PopularAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = PopularProductSerializer
    def get(self, request, *args, **kwargs):
        popular = Product.objects.filter(count_sold__gte=1)
        serializer = PopularProductSerializer(instance=popular, many=True)
        return Response(serializer.data)
class LimitedAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = PopularProductSerializer
    def get(self, request, *args, **kwargs):
        limited = Product.objects.filter(is_limited=True)
        serializer = PopularProductSerializer(instance=limited, many=True)
        return Response(serializer.data)
class ProductDetailAPIView(RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailsSerializer
    def get(self, request, *args, **kwargs):
        product = Product.objects.filter(id=kwargs['id'])
        serializer = ProductDetailsSerializer(instance=product, many=True)
        return Response(serializer.data[0])
class ProductReviewsAPIView(ListCreateAPIView):
    queryset = PruductRevies.objects.all()
    permission_classes = [IsAuthenticated]
    serializer_class = ReviewsSerializer
    def post(self, request, *args, **kwargs):
        user = self.request.user.pk
        profile = Profile.objects.get(id=user)
        reviews = PruductRevies.objects.update_or_create(
            author_id=profile.pk,
            email_id=profile.pk,
            rate=request.data['rate'],
            product_id=self.kwargs['id'],
            text=request.data['text'],
        )
        data = PruductRevies.objects.filter(id=self.kwargs['id'])
        return Response(data.values())

class TagsAPIView(ListAPIView):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    def get(self, request, *args, **kwargs):
        tags = Tag.objects.all()
        return Response(tags.values())

