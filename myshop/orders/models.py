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
    full_name = models.ForeignKey(Profile, on_delete=models.CASCADE)
    createdAt = models.DateTimeField(auto_now_add=True)
    products = models.ManyToManyField(Product)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    deliveryType = models.CharField(max_length=50, choices=DELIVERY_OPTIONS)
    paymentType = models.CharField(max_length=50, choices=PAYMENT_OPTIONS)
    totalCost = models.DecimalField(default=0, max_digits=10, decimal_places=2)
    status = models.CharField(max_length=100, default='InProgress')
    basket = models.ForeignKey(Basket, on_delete=models.CASCADE)

class DeliveryPrice(models.Model):
    delivery_cost = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    delivery_express_cost = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    delivery_free_cost = models.DecimalField(default=0, max_digits=8, decimal_places=2)
