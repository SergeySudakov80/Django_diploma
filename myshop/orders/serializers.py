from rest_framework import serializers

from myshop import settings
from shopapp.models import ProductImages, Product
from shopapp.serializers import CatalogSerializer, ProductSerializer, PopularProductSerializer
from orders.models import Basket, BasketProducts, Orders
class BasketSerializer(serializers.ModelSerializer):
    images = serializers.SerializerMethodField()
    class Meta:
        model = Basket
        fields = ('__all__')
    def to_representation(self, instance):
        data = CatalogSerializer(instance.product).data
        data['count'] = instance.quantity
        data['price'] = instance.product.price * instance.quantity
        return data

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Orders
        fields = ('__all__')
    def to_representation(self, instance):
        profile = instance.full_name
        products = BasketProducts.objects.filter(basket_id=instance.basket.id)
        print(instance.full_name_id)
        data = {
            'id': instance.pk,
            'createdAt': instance.createdAt,
            'fullName': profile.fullName,
            'email': profile.email,
            'phone': profile.phone,
            'deliveryType': instance.deliveryType,
            'paymentType': instance.paymentType,
            'totalCost': instance.totalCost,
            'status': instance.status,
            'city': instance.city,
            'address': instance.address,
            'products': BasketSerializer(products, many=True).data
        }
        return data