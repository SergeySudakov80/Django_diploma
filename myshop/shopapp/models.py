from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from users.models import User, Profile


def product_preview_directory_path(instans: 'Product', filename: str) -> str:
    return 'product/product_{pk}/preview/{filename}'.format(
        pk=instans.pk,
        filename=filename,
    )


def product_images_directory_path(instans: 'Product', filename: str) -> str:
    return 'product/{pk}/{filename}'.format(
        pk=instans.product_id,
        filename=filename,
    )


def category_images_directory_path(instans: 'Category', filename: str) -> str:
    return 'category/category_{pk}/images/{filename}'.format(
        pk=instans.pk,
        filename=filename,
    )


class Category(models.Model):
    """
        Модель категорий товаров
    """
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title


class SubCategory(models.Model):
    """
        Модель подкатегорий товаров
    """
    title = models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class ImageCategory(models.Model):
    """
        Модель изображений категорий
    """
    src = models.ImageField(null=True, blank=True, upload_to=category_images_directory_path)
    alt = models.CharField(max_length=50)
    category = models.OneToOneField(Category, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.alt


class ImageSubCategory(models.Model):
    """
        Модель изображений подкатегорий
    """
    src = models.ImageField(null=True, blank=True, upload_to=category_images_directory_path)
    alt = models.CharField(max_length=50)
    subcategories = models.OneToOneField(SubCategory, null=True, on_delete=models.CASCADE)

    def __str__(self):
        return self.alt


class Tag(models.Model):
    """
        Модель тегов товаров
    """
    name = models.CharField(max_length=50, null=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    """
        Модель Product представляет карточку товара
        который можно продавать в интернет-магазине
    """
    title = models.CharField(max_length=100)
    category = models.ForeignKey(SubCategory, on_delete=models.PROTECT, related_name='card')
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    count = models.IntegerField(default=0)
    count_sold = models.IntegerField(default=0)
    date = models.DateTimeField(auto_now=True)
    description = models.TextField(null=False, blank=True)
    fullDescription = models.TextField(null=False, blank=True)
    freeDelivery = models.BooleanField()
    available = models.BooleanField()
    is_limited = models.BooleanField(default=False)
    sale = models.BooleanField(default=False)
    salePrice = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    rating = models.DecimalField(
        default=0.00,
        max_digits=3,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(5)])
    preview = models.ImageField(null=True, blank=True, upload_to=product_preview_directory_path)
    tags = models.ManyToManyField(Tag)

    def get_rating(self):
        reviews = PruductRevies.objects.filter(product_id=self.pk).values_list(
            'rate', flat=True
        )
        if reviews.count() == 0:
            rating = 0
            return rating
        rating = sum(reviews) / reviews.count()
        return rating

    def __str__(self):
        return self.title


class ProductImages(models.Model):
    """
        Модель изображений товаров
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, related_name='images')
    src = models.ImageField(upload_to=product_images_directory_path)
    alt = models.CharField(max_length=50)


class PruductRevies(models.Model):
    """
        Модель отзывов о товаре
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, related_name='reviews')
    author = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='revies')
    email = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(null=False, blank=True)
    rate = models.PositiveSmallIntegerField(validators=[MaxValueValidator(5)])
    date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.rate


class ProductSpecifications(models.Model):
    """
        Модель характеристик товаров
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, null=True, related_name='specifications')
    name = models.CharField(max_length=100, blank=True, null=True)
    value = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.name}: {self.value}"
