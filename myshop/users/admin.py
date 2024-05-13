from profile import Profile

from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import User
from django.contrib import admin
from shopapp.models import Product, ProductImages, PruductRevies, Tag
from .models import Profile, Avatar
from shopapp.models import Category, SubCategory, ImageCategory, ImageSubCategory, ProductSpecifications
from orders.models import DeliveryPrice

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

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [
        ProductImagesInLine,
        SpecificationsInLine,
    ]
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


