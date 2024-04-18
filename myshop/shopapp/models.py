from django.db import models
#from mptt.models import MPTTModel, TreeForeignKey
from users.models import User

def product_preview_directory_path(instans: 'Product', filename: str) -> str:
    return 'products/product_{pk}/preview/{filename}'.format(
        pk=instans.pk,
        filename=filename,
    )
def product_images_directory_path(instans: 'ProductImages', filename: str) -> str:
    return 'products/product_{pk}/images/{filename}'.format(
        pk=instans.card.pk,
        filename=filename,
    )
def category_images_directory_path(instans: 'Category', filename: str) -> str:
    return 'category/category_{pk}/images/{filename}'.format(
        pk=instans.pk,
        filename=filename,
    )
class Category(models.Model):
    title = models.CharField(max_length=50)
    def __str__(self):
        return self.title
class SubCategory(models.Model):
    title = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    def __str__(self):
        return self.title
class ImageCategory(models.Model):
    scr = models.ImageField(null=True, blank=True, upload_to=category_images_directory_path)
    alt = models.CharField(max_length=50)
    category = models.OneToOneField(Category, null=True, on_delete=models.CASCADE)
    def __str__(self):
        return self.alt
class ImageSubCategory(models.Model):
    scr = models.ImageField(null=True, blank=True, upload_to=category_images_directory_path)
    alt = models.CharField(max_length=50)
    subcategory = models.OneToOneField(SubCategory, null=True, on_delete=models.CASCADE)
    def __str__(self):
        return self.alt
class Tag(models.Model):
    name = models.CharField(max_length=50, null=True)
    def __str__(self):
        return self.name
class Card(models.Model):
    """
        Модель Card представляет карточку товара
        который можно продавать в интернет-магазине
    """
    title = models.CharField(max_length=100)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.PROTECT, related_name='card')
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    count = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now=True)
    description = models.TextField(null=False, blank=True)
    fullDescription = models.TextField(null=False, blank=True)
    freeDelivery = models.BooleanField()
    available = models.BooleanField()
    rating = models.DecimalField(default=0, max_digits=2, decimal_places=1)
    preview = models.ImageField(null=True, blank=True, upload_to=product_preview_directory_path)
    tags = models.ManyToManyField(Tag)
    def __str__(self):
        return self.title
class ProductImages(models.Model):
    card = models.ForeignKey(Card, on_delete=models.CASCADE, null=True, related_name='images')
    src = models.ImageField(null=True, blank=True, upload_to=product_images_directory_path)
    alt = models.CharField(max_length=200, null=False, blank=True)


class PruductRevies(models.Model):
    card = models.ForeignKey(Card, on_delete=models.CASCADE, null=True, related_name='reviews')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='revies')
    email = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(null=False, blank=True)
    rate = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now=True)
class ProductSpecifications(models.Model):
    name = models.CharField(max_length=100)
    value = models.CharField(max_length=200)



