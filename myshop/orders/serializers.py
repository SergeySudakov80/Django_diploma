from rest_framework import serializers

from myshop import settings
from shopapp.models import ProductImages
from shopapp.serializers import CatalogSerializer
from orders.models import Basket, BasketProducts
class BasketSerializer(serializers.ModelSerializer):
    images = serializers.SerializerMethodField()
    class Meta:
        model = Basket
        fields = ('__all__')
    def to_representation(self, instance):
        data = CatalogSerializer(instance.product).data
        data['count'] = instance.quantity
        return data

