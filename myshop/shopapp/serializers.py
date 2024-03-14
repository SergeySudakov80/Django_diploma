from rest_framework import serializers

from .models import Product, ProductImages, PruductRevies, Category

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImages
        fields = '__all__'
class ProductReviesSerializer(serializers.ModelSerializer):
    class Meta:
        model = PruductRevies
        fields = '__all__'
class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, required=False)
    reviews = ProductReviesSerializer(many=True, required=False)
    class Meta:
        model = Product
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

