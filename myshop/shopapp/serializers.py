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
    images = serializers.SerializerMethodField()
    tags = serializers.SerializerMethodField()
    reviews = serializers.SerializerMethodField()
    rating = serializers.DecimalField(max_digits=1, decimal_places=1)
    specifications = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ('__all__')
    def get_images(self, obj):
        queryset = ProductImages.objects.filter(product=obj)
        return queryset.values()
    def get_tags(self, obj):
        queryset = Tag.objects.filter(product=obj)
        return queryset.values()
    def get_reviews(self, obj):
        queryset = PruductRevies.objects.filter(product=obj)
        return queryset.values()
    def get_specifications(self, obj):
        queryset = ProductSpecifications.objects.filter(product=obj)
        return queryset.values()
class PopularProductSerializer(ProductSerializer):
    class Meta:
        model = Product
        fields = ('__all__')
class CatalogSerializer(ProductSerializer):
    class Meta:
        model = Product
        fields = ('__all__')
    def get_images(self, obj):
        queryset = ProductImages.objects.filter(product=obj)
        return [{'src': settings.MEDIA_URL + image['src'], 'alt': image['alt']} for image in queryset.values()]

class ProductDetailsSerializer(ProductSerializer):
    images = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = ('__all__')
    def get_images(self, obj):
        queryset = ProductImages.objects.filter(product=obj)
        return [{'src': os.path.basename(image['src']), 'alt': image['alt']} for image in queryset.values()]
class ReviewsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PruductRevies
        fields = ('__all__')
    def create(self, validated_data):
        reviews = PruductRevies.objects.create(**validated_data)
        return reviews
class CategorySerializer(serializers.ModelSerializer):
    subcategories = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()
    class Meta:
        model = Category
        fields = ('__all__')
    def get_subcategories(self, obj):
        queryset = SubCategory.objects.filter(category_id=obj)
        image_sub = ImageSubCategory.objects.filter(subcategories__category=obj)
        print(queryset.values())
        print(image_sub.filter(subcategories=3).values('src').first())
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
    def get_image(self, obj):
        queryset = ImageCategory.objects.filter(category_id=obj)
        return {'src': settings.MEDIA_URL + queryset.values()[0]['src'], 'alt': queryset.values()[0]['alt']}
class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('__all__')

