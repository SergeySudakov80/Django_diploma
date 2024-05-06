from rest_framework import serializers
from shopapp.serializers import ProductSerializer
from orders.models import Basket, BasketProducts
class BasketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Basket
        fields = ('__all__')