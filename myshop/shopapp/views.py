import random
from rest_framework.generics import ListCreateAPIView, ListAPIView, RetrieveAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from rest_framework.response import Response
from .models import Product, Category, Tag, PruductRevies
from .filters import ProductFilter
from users.models import Profile
from .serializers import (
    ProductSerializer,
    ProductDetailsSerializer,
    CatalogSerializer,
    CategorySerializer,
    TagSerializer,
    ReviewsSerializer,
)
from django_filters.rest_framework import DjangoFilterBackend


class CustomPagination(PageNumberPagination):
    """
        Класс для настройки работы пагинации.
    """
    page_size_query_param = 'limit'
    max_page_size = 20
    page_query_param = 'currentPage'


class CatalogAPIView(ListAPIView):
    """
        Класс для вывода каталога всех продуктов с учётом фильтрации и пагинации.
    """
    queryset = Product.objects.all()
    serializer_class = CatalogSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = (DjangoFilterBackend,)
    filterset_class = ProductFilter
    pagination_class = CustomPagination

    def get(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        page = self.paginate_queryset(queryset)
        current_page = request.query_params['currentPage']
        serializer = CatalogSerializer(page, many=True)
        count_objects = len(queryset)
        if count_objects % 20 > 0:
            count_pages = count_objects // 20 + 1
        else:
            count_pages = count_objects // 20
        return Response({
            'items': serializer.data,
            "currentPage": int(current_page),
            "lastPage": count_pages
        })


class SaleProductAPIView(ListAPIView):
    """
        Класс для вывода товаров распродажи.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    pagination_class = CustomPagination

    def get(self, request, *args, **kwargs):
        queryset = Product.objects.filter(sale=True)
        page = self.paginate_queryset(queryset)
        current_page = request.query_params['currentPage']
        serializer = CatalogSerializer(page, many=True)
        count_objects = len(queryset)
        if count_objects % 20 > 0:
            count_pages = count_objects // 20 + 1
        else:
            count_pages = count_objects // 20
        return Response({
            'items': serializer.data,
            'currentPage': int(current_page),
            'lastPage': count_pages,
        })


class CategoryProduct(ListAPIView):
    """
        Класс для вывода категории и подкатегории товаров.
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, *args, **kwargs):
        categorys = Category.objects.all()
        serializer = CategorySerializer(instance=categorys, many=True)
        return Response(serializer.data)


class BannersAPIView(ListAPIView):
    """
        Класс для вывода 3 случайных товаров из каталога.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request, *args, **kwargs):
        banners = Product.objects.all()
        serializer = ProductSerializer(instance=banners, many=True)
        return Response(random.choices(serializer.data, k=3))


class PopularAPIView(ListAPIView):
    """
        Класс для вывода популярных товаров по колличеству покупок.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request, *args, **kwargs):
        popular = Product.objects.filter(rating__gte=4)
        serializer = ProductSerializer(instance=popular, many=True)
        return Response(serializer.data)


class LimitedAPIView(ListAPIView):
    """
        Класс для вывода лимитированных товаров.
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get(self, request, *args, **kwargs):
        limited = Product.objects.filter(count__lte=5)
        serializer = ProductSerializer(instance=limited, many=True)
        return Response(serializer.data)


class ProductDetailAPIView(RetrieveAPIView):
    """
        Класс для вывода детализации товара.
    """
    queryset = Product.objects.all()
    serializer_class = ProductDetailsSerializer

    def get(self, request, *args, **kwargs):
        product = Product.objects.filter(id=kwargs['id'])
        serializer = ProductDetailsSerializer(instance=product, many=True)
        return Response(serializer.data[0])


class ProductReviewsAPIView(ListCreateAPIView):
    """
        Класс для записи отзыва о товаре.
    """
    queryset = PruductRevies.objects.all()
    permission_classes = [IsAuthenticated]
    serializer_class = ReviewsSerializer

    def post(self, request, *args, **kwargs):
        user = self.request.user.pk
        profile = Profile.objects.get(id=user)
        review = PruductRevies.objects.create(
            author=profile.fullName,
            email=profile.email,
            rate=request.data['rate'],
            product_id=self.kwargs['id'],
            text=request.data['text'],
        )
        product = Product.objects.get(id=self.kwargs['id'])
        reviews = PruductRevies.objects.filter(product=product.id)
        sum_rate = 0
        for rate in reviews.values():
            sum_rate += rate['rate']
        res_rate = sum_rate / len(reviews.values())
        rating = round(res_rate, 2)
        product.rating = rating
        product.save()
        data = PruductRevies.objects.filter(id=self.kwargs['id'])
        return Response(data.values())


class TagsAPIView(ListAPIView):
    """
        Класс для вывода тегов товаров.
    """
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, *args, **kwargs):
        tags = Tag.objects.all()
        return Response(tags.values())
