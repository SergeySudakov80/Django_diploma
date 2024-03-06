from django.contrib.auth.models import User
from django.db import models

def product_preview_directory_path(instans: 'Product', filename: str) -> str:
    return 'products/product_{pk}/preview/{filename}'.format(
        pk=instans.pk,
        filename=filename,
    )
def product_images_directory_path(instans: 'ProductImages', filename: str) -> str:
    return 'products/product_{pk}/images/{filename}'.format(
        pk=instans.product.pk,
        filename=filename,
    )
def category_images_directory_path(instans: 'Category', filename: str) -> str:
    return 'category/category_{pk}/images/{filename}'.format(
        pk=instans.category.pk,
        filename=filename,
    )
class Category(models.Model):
    title = models.CharField(max_length=100)
    images = models.ImageField(null=True, blank=True, upload_to=category_images_directory_path)
    def __str__(self):
        return self.title
class Subcategory(models.Model):
    title = models.CharField(max_length=100)
    images = models.ImageField(null=True, blank=True, upload_to=category_images_directory_path)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    def __str__(self):
        return self.title

class Product(models.Model):
    """
        Модель Product представляет товар
        который можно продавать в интернет-магазине
    """
    title = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    subcategory = models.ForeignKey(Subcategory, unique=True, on_delete=models.CASCADE)
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    count = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now=True)
    description = models.TextField(null=False, blank=True)
    fullDescription = models.TextField(null=False, blank=True)
    freeDelivery = models.BooleanField()
    rating = models.DecimalField(default=0, max_digits=2, decimal_places=1)
    preview = models.ImageField(null=True, blank=True, upload_to=product_preview_directory_path)
    def __str__(self):
        return self.title
class ProductImages(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    images = models.ImageField(null=True, blank=True, upload_to=product_images_directory_path)
    description = models.CharField(max_length=200, null=False, blank=True)
class ProductTags(models.Model):
    pass
class PruductRevies(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='revies')
    email = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(null=False, blank=True)
    rate = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now=True)
class ProductSpecifications(models.Model):
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=200)



