from rest_framework import serializers
from shopapp.serializers import CatalogSerializer
from orders.models import Basket, BasketProducts, Orders


class BasketSerializer(serializers.ModelSerializer):
    """
        Сериализатор, отвечающий за получение корзины из БД
    """
    class Meta:
        model = Basket
        fields = '__all__'

    def to_representation(self, instance):
        """
            Изменение количества товара в корзине.

        """
        data = CatalogSerializer(instance.product).data
        data['count'] = instance.quantity
        return data


class OrderSerializer(serializers.ModelSerializer):
    """
        Сериализатор для получения заказа из БД.
    """
    products = serializers.SerializerMethodField()
    totalCost = serializers.SerializerMethodField()

    class Meta:
        model = Orders
        fields = '__all__'

    @staticmethod
    def get_products(obj):
        """
            Получения всех товаров из корзины.
        """
        products = BasketProducts.objects.filter(basket__orders=obj)
        return BasketSerializer(products, many=True).data

    @staticmethod
    def get_totalCost(obj):
        return obj.totalCost
