from .models import User
from django.contrib import admin
from shopapp.models import Product, ProductImages, PruductRevies, Tag
from .models import Profile, Avatar
from shopapp.models import Category, SubCategory, ImageCategory, ImageSubCategory, ProductSpecifications
from orders.models import DeliveryPrice, Orders, OrderProducts

admin.site.register(Profile)
admin.site.register(User)
admin.site.register(Avatar)
admin.site.register(DeliveryPrice)


@admin.register(Tag)
class Tags(admin.ModelAdmin):
    pass


class ProductImagesInLine(admin.StackedInline):
    model = ProductImages


class ProductReviewsInLine(admin.StackedInline):
    model = PruductRevies


class SubCategoryInLine(admin.StackedInline):
    model = SubCategory


class ImageCategoryInLine(admin.StackedInline):
    model = ImageCategory


class ImageSubCategoryInLine(admin.StackedInline):
    model = ImageSubCategory


class SpecificationsInLine(admin.StackedInline):
    model = ProductSpecifications


class DeliveryPriceInLine(admin.StackedInline):
    model = DeliveryPrice


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [
        ProductImagesInLine,
        SpecificationsInLine,
    ]
    list_display = 'id', 'title', 'price', 'count', 'rating', 'category'
    list_display_links = 'title',
    search_fields = 'title',


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = [
        SubCategoryInLine,
        ImageCategoryInLine,
    ]


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    inlines = [
        ImageSubCategoryInLine,
    ]


@admin.register(Orders)
class OrdersAdmin(admin.ModelAdmin):
    list_display = 'id', 'address', 'status', 'deliveryType', 'paymentError', 'createdAt',


@admin.register(OrderProducts)
class ProductOrdersInLine(admin.ModelAdmin):
    list_display = 'product', 'count', 'order_id',
    list_filter = 'order_id',
