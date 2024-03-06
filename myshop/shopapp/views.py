from django.forms import model_to_dict
from rest_framework import generics
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Product
from .serializers import ProductSerializer

class ProductAPIView(APIView):
    def get(self, request):
        products = Product.objects.all().values()
        return Response({'products': products})


    # def post(self, request):
    #     product_new = Product.objects.create(
    #         title=request.data['title'],
    #         price=request.data['price'],
    #         count=request.data['count'],
    #         category_id=request.data['category'],
    #         subcategory_id=request.data['subcategory'],
    #         freeDelivery=request.data['freeDelivery']
    #     )
    #     return Response({'product': model_to_dict(product_new)})
# class ProductAPIView(generics.ListAPIView):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer