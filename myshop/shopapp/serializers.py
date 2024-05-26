from rest_framework import serializers
import os
from myshop import settings
from .models import (
    Product,
    ProductImages,
    PruductRevies,
    Category,
    SubCategory,
    ImageCategory,
    ImageSubCategory,
    Tag,
    ProductSpecifications,
)


class ProductSerializer(serializers.ModelSerializer):
    """
        Класс сериализатор для объекта Product.
    """
    images = serializers.SerializerMethodField()
    tags = serializers.SerializerMethodField()
    reviews = serializers.SerializerMethodField()
    rating = serializers.DecimalField(max_digits=1, decimal_places=1)
    specifications = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = '__all__'

    @staticmethod
    def get_images(obj):
        queryset = ProductImages.objects.filter(product=obj)
        return queryset.values()

    @staticmethod
    def get_tags(obj):
        queryset = Tag.objects.filter(product=obj)
        return queryset.values()

    @staticmethod
    def get_reviews(obj):
        queryset = PruductRevies.objects.filter(product=obj)
        return queryset.values()

    @staticmethod
    def get_specifications(obj):
        queryset = ProductSpecifications.objects.filter(product=obj)
        return queryset.values()


class CatalogSerializer(ProductSerializer):
    """
        Сериализатор каталога товаров.
    """
    class Meta:
        model = Product
        fields = '__all__'

    def get_images(self, obj):
        queryset = ProductImages.objects.filter(product=obj)
        return [{'src': settings.MEDIA_URL + image['src'], 'alt': image['alt']} for image in queryset.values()]


class ProductDetailsSerializer(ProductSerializer):
    """
        Сериализатор детализации товаров.
    """
    images = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = '__all__'

    def get_images(self, obj):
        queryset = ProductImages.objects.filter(product=obj)
        return [{'src': os.path.basename(image['src']), 'alt': image['alt']} for image in queryset.values()]


class ReviewsSerializer(serializers.ModelSerializer):
    """
        Сериализатор отзывов о товаре.
    """
    class Meta:
        model = PruductRevies
        fields = '__all__'

    def create(self, validated_data):
        reviews = PruductRevies.objects.create(**validated_data)
        return reviews


class CategorySerializer(serializers.ModelSerializer):
    """
        Сериализатор категорий товаров.
    """
    subcategories = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = '__all__'

    @staticmethod
    def get_subcategories(obj):
        """
            Получение подкатегорий товаров.
        """
        queryset = SubCategory.objects.filter(category_id=obj)
        image_sub = ImageSubCategory.objects.filter(subcategories__category=obj)
        return [
            {
                'id': query['id'],
                'title': query['title'],
                'image': {
                    'src': settings.MEDIA_URL + image_sub.filter(subcategories=query['id']).values('src').first()['src'],
                    'alt': settings.MEDIA_URL + image_sub.filter(subcategories=query['id']).values('alt').first()['alt'],
                }
            } for query in queryset.values()
        ]

    @staticmethod
    def get_image(obj):
        queryset = ImageCategory.objects.filter(category_id=obj)
        return {'src': settings.MEDIA_URL + queryset.values()[0]['src'],
                'alt': queryset.values()[0]['alt']}


class TagSerializer(serializers.ModelSerializer):
    """
        Сериализатор тегов товаров.
    """
    class Meta:
        model = Tag
        fields = '__all__'
