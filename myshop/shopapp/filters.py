from django_filters import FilterSet,  AllValuesFilter, NumberFilter, BooleanFilter
from .models import Product
from django_filters import rest_framework as filters
from rest_framework.filters import SearchFilter

class ProductFilter(filters.FilterSet):
    def filter_queryset(self, queryset, *args, **kwargs):
        print(self.request.query_params)
        data_request = self.request.query_params
        minprice = int(data_request['filter[minPrice]'])
        maxprice = int(data_request['filter[maxPrice]'])
        delivery = data_request['filter[freeDelivery]']
        available = data_request['filter[available]']
        if delivery == 'true':
            delivery = True
        else:
            delivery = False
        if available == 'true':
            available = True
        else:
            available = False


        if data_request['filter[name]']:
            data = Product.objects.filter(
                title=data_request['filter[name]'],
                price__range=(minprice, maxprice)
            )
        else:
            data = Product.objects.filter(
                title__isnull=False,
                price__range=(minprice, maxprice),
                freeDelivery=delivery,
                available=available,
            )
        sort = data_request['sort']
        sorttype = data_request['sortType']
        if sorttype == 'inc':
            sort = sort
        else:
            sort = '-'+sort
        data = data.order_by(sort)
        return data

    class Meta:
        model = Product
        fields = ['title', 'price']

