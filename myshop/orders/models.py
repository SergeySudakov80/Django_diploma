from django.db import models
from users.models import User, Profile
from shopapp.models import Product


class Basket(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True)
    session_key = models.CharField(max_length=100, null=True)


class BasketProducts(models.Model):
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=0)


class Orders(models.Model):
    DELIVERY_OPTIONS = (
        ('delivery', 'Доставка'),
        ('express', 'Экспресс доставка'),
    )
    PAYMENT_OPTIONS = (
        ('online', 'Онлайн оплата'),
        ('online_rand', 'Оплата со случайного счёта'),
    )
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, null=True)
    fullName = models.CharField(max_length=20, null=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    email = models.EmailField(null=True)
    phone = models.IntegerField(null=True)
    #products = models.ManyToManyField(Product)
    city = models.CharField(max_length=100, null=True)
    address = models.CharField(max_length=100, null=True)
    deliveryType = models.CharField(max_length=50, choices=DELIVERY_OPTIONS, default='delivery')
    paymentType = models.CharField(max_length=50, choices=PAYMENT_OPTIONS, default='online')
    paymentError = models.CharField(max_length=50, null=True)
    totalCost = models.DecimalField(default=0, max_digits=10, decimal_places=2)
    status = models.CharField(max_length=100, default='InProgress')
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE)


class OrderProducts(models.Model):
    order = models.ForeignKey(Orders, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    count = models.IntegerField(default=0)


class DeliveryPrice(models.Model):
    delivery_cost = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    delivery_express_cost = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    delivery_free_cost = models.DecimalField(default=0, max_digits=8, decimal_places=2)


class Payment(models.Model):
    order = models.ForeignKey(Orders, on_delete=models.CASCADE)
    number = models.CharField(max_length=8)
    month = models.CharField(max_length=2)
    year = models.CharField(max_length=4)
    code = models.CharField(max_length=3)
    success = models.BooleanField(default=False)
