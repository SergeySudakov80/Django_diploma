import datetime
import random
from rest_framework.response import Response
from .models import Basket, BasketProducts, Orders, OrderProducts, DeliveryPrice, Payment
from rest_framework.generics import ListCreateAPIView, CreateAPIView
from rest_framework.permissions import IsAuthenticated, AllowAny
from shopapp.models import Product
from .serializers import (
    BasketSerializer,
    OrderSerializer,
)
from users.models import Profile


class BasketAPIView(ListCreateAPIView):
    """
        Класс для создания корзины (при первом добавлении товара)
         для анонимного и авторизованного пользователя.
            Метод get отображает все товары в корзине.
            Метод post добавляет нужное количество товара в корзину.
            Метод delete уменьшает количество или удаляет товар полностью.

    """
    queryset = Basket.objects.all()
    serializer_class = BasketSerializer
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            if not request.session.session_key:
                request.session.create()
            key = request.session.session_key
            queryset = BasketProducts.objects.filter(basket__session_key=key)
        else:
            queryset = BasketProducts.objects.filter(basket__user=request.user)
        serializer = BasketSerializer(queryset, many=True)
        return Response(serializer.data, status=200)

    def post(self, request, *args, **kwargs):
        product = Product.objects.get(id=request.data['id'])
        if request.user.is_anonymous:
            key = request.session.session_key
            basket, created = Basket.objects.update_or_create(session_key=key)
        else:
            basket, created = Basket.objects.update_or_create(user=request.user)
        basket_product, created = BasketProducts.objects.update_or_create(basket=basket, product=product)
        basket_product.quantity += request.data['count']
        basket_product.save()
        basket_products = BasketProducts.objects.filter(basket=basket)
        serializer = BasketSerializer(basket_products, many=True)
        return Response(serializer.data, status=200)

    def delete(self, request):
        product = Product.objects.get(id=request.data['id'])
        if request.user.is_anonymous:
            key = request.session.session_key
            basket = Basket.objects.get(session_key=key)
            basket_product = BasketProducts.objects.get(basket=basket, product=product)
        else:
            basket = self.request.user.basket
            basket_product = BasketProducts.objects.get(basket=basket, product=product)
        if basket_product.quantity > request.data['count']:
            basket_product.quantity -= request.data['count']
            basket_product.save()
        else:
            basket_product.delete()
        basket_products = BasketProducts.objects.filter(basket=basket)
        serializer = BasketSerializer(basket_products, many=True)
        return Response(serializer.data)


class CreateOrdersAPIView(CreateAPIView):
    """
        Класс для создание заказа в БД.
    """
    queryset = Orders.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [AllowAny]

    def get(self, request):
        """
            Получение истории заказов покупателя.
        """
        orders = Orders.objects.filter(basket__user=request.user.id)
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        delivery = DeliveryPrice.objects.all().values()[0]
        totalCost = sum(float(i['price']) * i['count'] for i in request.data)
        if totalCost <= delivery['delivery_free_cost']:
            """
                Увеличение суммы заказа, если общая стоимость всех товаров
                не превышает установленную сумму 'delivery_free_cost'.
                Данный параметр можно изменять в админке.
            """
            totalCost += float(delivery['delivery_cost'])
        if request.user.is_anonymous:
            key = request.session.session_key
            basket = Basket.objects.filter(session_key=key)
            order, created = Orders.objects.update_or_create(
                basket_id=basket.values()[0]['id'],
                totalCost=totalCost,
            )

            return Response({'orderId': order.pk})
        else:
            basket = Basket.objects.get(id=self.request.user.basket.id)
            profile = Profile.objects.get(user=request.user)
            order, created = Orders.objects.update_or_create(
                fullName=profile.fullName,
                phone=profile.phone,
                email=profile.email,
                basket_id=basket.id,
                totalCost=totalCost,
            )
            return Response({'orderId': order.id})


class DetailOrderAPIView(ListCreateAPIView):
    """
        Класс для оформления заказа с заполнением параметров заказа.
    """
    queryset = Orders.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        """
            Заполнение недостающей информации о клиенте из его профиля.
        """
        profile = Profile.objects.get(user_id=request.user.id)
        order = Orders.objects.get(id=kwargs['id'])
        if not order.fullName:
            Orders.objects.filter(id=order.id).update(
                fullName=profile.fullName,
                email=profile.email,
                phone=profile.phone
            )
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=200)

    def post(self, request, **kwargs):
        """
            Обработка полученной информации о заказе.
        """
        delivery = DeliveryPrice.objects.all()[0]
        order = Orders.objects.get(id=kwargs['id'])
        if request.data['deliveryType'] == 'express':
            """Если заказ "Экспресс", добавляется к полной стоимиости значение
                "delivery_express_cost", установленное в админке.
            """
            order.totalCost += delivery.delivery_express_cost
        order.address = request.data['address']
        order.city = request.data['city']
        order.paymentType = request.data['paymentType']
        order.save()
        basket = Basket.objects.get(id=order.basket_id)
        basket.user_id = request.user.id
        basket.save()
        return Response({'orderId': order.id}, status=200)


class PaymentAPIView(ListCreateAPIView):
    """
        Класс проверки наличия товара и корректности введенных данных карты.
        В случае корректности всех данных, происходит оплата, и изменение остатка товара на складе.
        Так же очищается корзина покупателя (но не удаляется, для последующих покупок).
    """

    queryset = Payment.objects.all()
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        return Response(status=200)

    def post(self, request, *args, **kwargs):
        data = request.data
        order = Orders.objects.get(id=kwargs['id'])
        if order.paymentType == 'someone':
            card_number = random.randint(10000000, 99999999)
        else:
            card_number = data['number']
        end_year = int(data['year'])
        end_month = int(data['month'])
        current_year = datetime.datetime.now().year % 100
        current_month = datetime.datetime.now().month
        if len(str(card_number)) != 8 or int(card_number) % 2 != 0:
            print('Card invalid!')
            return Response({'error': 'Некорректный номер банковской карты'}, status=400)
        if end_year <= current_year and end_month < current_month:
            print('Payment expired')
            order = Orders.objects.get(id=kwargs['id'])
            order.paymentError = 'Payment expired'
            order.save()
            return Response({'error': 'Срок действия карты истёк'}, status=400)
        basket = Basket.objects.get(user=request.user)
        basket_products = BasketProducts.objects.filter(basket=basket)
        for basket_product in basket_products:
            product = Product.objects.get(id=basket_product.product_id)
            if product.count < basket_product.quantity:
                print('Количество товара на складе не достаточно!')
                return Response({'error': 'Недостаточно товара на складе'})
            product.count -= basket_product.quantity
            product.save()
            OrderProducts.objects.create(
                order_id=order.id,
                product_id=product.id,
                count=basket_product.quantity,
            )
        basket_products.delete()
        order = Orders.objects.get(id=kwargs['id'])
        payment = Payment.objects.create(
            order=order,
            number=card_number,
            success=True,
        )
        order.status = 'paid'
        order.save()
        return Response(status=200)
