from django.contrib.auth import login
from django.shortcuts import render, redirect
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Basket, BasketProducts, Orders, DeliveryPrice
from rest_framework.generics import ListCreateAPIView, ListAPIView, RetrieveAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated, AllowAny
from shopapp.models import Product
from .serializers import BasketSerializer, OrderSerializer
from users.models import Profile
from shopapp.serializers import ProductSerializer, PopularProductSerializer

class BasketAPIView(ListCreateAPIView):
    queryset = Basket.objects.all()
    serializer_class = BasketSerializer
    permission_classes = [AllowAny]
    def get(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            if not request.session.session_key:
                request.session.create()
            key = request.session.session_key
            basket, created = Basket.objects.update_or_create(session_key=key)
            queryset = BasketProducts.objects.filter(basket__session_key=key)
            serializer = BasketSerializer(queryset, many=True)
            return Response(serializer.data, status=200)
        else:
            basket, created = Basket.objects.update_or_create(user=request.user)
            queryset = BasketProducts.objects.filter(basket__user=request.user)
            serializer = BasketSerializer(queryset, many=True)
            return Response(serializer.data, status=200)
    def post(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            key = request.session.session_key
            basket, created = Basket.objects.update_or_create(session_key=key)
            product = Product.objects.get(id=request.data['id'])
            basket_product, created = BasketProducts.objects.update_or_create(basket=basket, product=product)
            basket_product.quantity += request.data['count']
            basket_product.save()
            basket_products = BasketProducts.objects.filter(basket=basket)
            serializer = BasketSerializer(basket_products, many=True)
            return Response(serializer.data, status=200)
        basket, created = Basket.objects.update_or_create(user=request.user)
        product = Product.objects.get(id=request.data['id'])
        basket_product, created = BasketProducts.objects.update_or_create(basket=basket, product=product)
        basket_product.quantity += request.data['count']
        basket_product.save()
        basket_products = BasketProducts.objects.filter(basket=basket)
        serializer = BasketSerializer(basket_products, many=True)
        return Response(serializer.data, status=200)
    def delete(self, request):
        if request.user.is_anonymous:
            key = request.session.session_key
            basket = Basket.objects.filter(session_key=key)
            product = Product.objects.get(id=request.data['id'])
            basket_product = BasketProducts.objects.get(basket=basket.values()[0]['id'], product=product)
            if basket_product.quantity > request.data['count']:
                basket_product.quantity -= request.data['count']
                basket_product.save()
            else:
                basket_product.delete()
            basket_products = BasketProducts.objects.filter(basket=basket.values()[0]['id'])
            serializer = BasketSerializer(basket_products, many=True)
            return Response(serializer.data)
        basket = self.request.user.basket
        product = Product.objects.get(id=request.data['id'])
        basket_product = BasketProducts.objects.get(basket=basket, product=product)
        if basket_product.quantity > request.data['count']:
            basket_product.quantity -= request.data['count']
            basket_product.save()
        else:
            basket_product.delete()
        basket_products = BasketProducts.objects.filter(basket=basket)
        serializer = BasketSerializer(basket_products, many=True)
        return Response(serializer.data)

class CreateOrdersAPIView(ListCreateAPIView):
    queryset = Orders.objects.all()
    serializer_class = BasketSerializer
    permission_classes = [AllowAny]
    def post(self, request, *args, **kwargs):
        if request.user.is_anonymous:
            key = request.session.session_key
            basket = Basket.objects.filter(session_key=key)
            order = Orders.objects.create(basket_id=basket.values()[0]['id'])
            #basket = Basket.objects.get(id=self.request.user.basket.id)
            print(order)

            return Response({'orderId': order.pk})
        basket = Basket.objects.get(id=self.request.user.basket.id)
        profile = Profile.objects.get(user=request.user)
        basket_products = BasketProducts.objects.filter(basket__user=request.user)
        total_cost = 0
        order = Orders.objects.create(full_name=profile, basket=basket)
        for item in basket_products:
            product = Product.objects.get(pk=item.product.pk)
            #product.count_of_orders = item.quantity
            order.totalCost += item.product.price * item.quantity
            order.save()
        delivery_price = DeliveryPrice.objects.get(id=1)
        if order.totalCost <= delivery_price.delivery_free_cost:
            order.totalCost += delivery_price.delivery_cost
        else:
            order.totalCost = total_cost
        order.save()
        return Response({'orderId': order.pk})

    def get(self, request, *args, **kwargs):
        print(request.user, args, kwargs)
        order = Orders.objects.get(id=kwargs['id'])
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=200)

class DetailOrderAPIView(APIView):
    def get(self, request, *args, **kwargs):
        print(request.user.id, args, kwargs)
        order = Orders.objects.get(id=kwargs['id'])
        if order.full_name_id is None:
            print('zkjdhgk;gz;k;')
            order.full_name_id = request.user.id
        #order = Orders.objects.get(id=kwargs['id'])
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=200)
