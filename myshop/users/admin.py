from profile import Profile

from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import User
from django.contrib import admin
from shopapp.models import Card, ProductImages, PruductRevies, Tag
from .models import Profile, Avatar
from shopapp.models import Category, SubCategory, ImageCategory, ImageSubCategory


admin.site.register(Profile)
admin.site.register(User)
admin.site.register(Avatar)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(ImageCategory)
admin.site.register(ImageSubCategory)

@admin.register(Tag)
class Tags(admin.ModelAdmin):
    pass
class ProductImagesInLine(admin.StackedInline):
    model = ProductImages
class ProductReviewsInLine(admin.StackedInline):
    model = PruductRevies

# class CategoryInLine(admin.StackedInline):
#     model = Category

@admin.register(Card)
class ProductAdmin(admin.ModelAdmin):
    inlines = [
        ProductReviewsInLine,
        ProductImagesInLine,
    ]
# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     inlines = [
#         CategoryInLine,
#     ]
#     list_display = 'parent', 'title'


