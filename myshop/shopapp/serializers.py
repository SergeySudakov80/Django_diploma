from rest_framework import serializers
import os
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

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImages
        fields = ('__all__')
class ProductReviesSerializer(serializers.ModelSerializer):
    class Meta:
        model = PruductRevies
        fields = '__all__'
class PopularProductSerializer(serializers.ModelSerializer):
    images = serializers.SerializerMethodField()
    tags = serializers.SerializerMethodField()
    reviews = serializers.SerializerMethodField()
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
        return [
            {'src': os.path.basename(image['src']),
             'alt': image['alt'],
             }
            for image in queryset.values()
        ]
    def get_tags(self, obj):
        queryset = Tag.objects.filter(product=obj)
        return queryset.values()
    def get_reviews(self, obj):
        queryset = PruductRevies.objects.filter(product=obj)
        return queryset.values()
    def get_specifications(self, obj):
        queryset = ProductSpecifications.objects.filter(product=obj)
        return queryset.values()
class SubCategorySerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    class Meta:
        model = SubCategory
        fields = ('__all__')
    def get_image(self, obj):
        queryset = ImageSubCategory.objects.filter(subcategory=obj)
        return queryset.values()
class CategorySerializer(serializers.ModelSerializer):
    subcategory = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()
    class Meta:
        model = Category
        fields = 'id', 'title', 'image', 'subcategory',
    def get_subcategory(self, obj):
        image = serializers.SerializerMethodField()
        queryset = SubCategory.objects.all()
        return queryset.values()
    def get_image(self, obj):
        queryset = ImageCategory.objects.filter(category_id=obj)
        return queryset.values()
class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('__all__')

