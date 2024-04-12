from profile import Profile

from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from .forms import CustomUserChangeForm, CustomUserCreationForm
from .models import User
from django.contrib import admin
from shopapp.models import Product, Category, ProductImages, PruductRevies, Tag
from .models import Profile, Avatar

# class ProfileInline(admin.StackedInline):
#     model = Profile
#     can_delete = False
#     verbose_name_plural = "Profile"

# @admin.register(User)
# class CustomUserAdmin(UserAdmin):
#     # add_form = CustomUserCreationForm
#     # form = CustomUserChangeForm
#     model = User
#     list_display = (
#         "username",
#         "email",
#         "is_active",
#         "is_staff",
#         "is_superuser",
#         "last_login",
#     )
#     list_filter = ("is_active", "is_staff", "is_superuser")
#     fieldsets = (
#         (None, {"fields": ("username", "email", "password")}),
#         (
#             "Permissions",
#             {
#                 "fields": (
#                     "is_staff",
#                     "is_active",
#                     "is_superuser",
#                     "groups",
#                     "user_permissions",
#                 )
#             },
#         ),
#         ("Dates", {"fields": ("last_login", "date_joined")}),
#     )
#     add_fieldsets = (
#         (
#             None,
#             {
#                 "classes": ("wide",),
#                 "fields": (
#                     "username",
#                     "email",
#                     "password1",
#                     "password2",
#                     "is_staff",
#                     "is_active",
#                 ),
#             },
#         ),
#     )
#     search_fields = ('username',)
#     ordering = ('username',)
#     inlines = (ProfileInline,)
admin.site.register(Profile)
admin.site.register(User)
admin.site.register(Avatar)

@admin.register(Tag)
class Tags(admin.ModelAdmin):
    pass
class ProductImagesInLine(admin.StackedInline):
    model = ProductImages
class ProductReviewsInLine(admin.StackedInline):
    model = PruductRevies

class CategoryInLine(admin.StackedInline):
    model = Category

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    inlines = [
        ProductReviewsInLine,
        ProductImagesInLine,
    ]
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    inlines = [
        CategoryInLine,
    ]
    list_display = 'parent', 'title'


