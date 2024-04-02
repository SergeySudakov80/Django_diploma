# from django.contrib import admin
# from .models import Product, Category, ProductImages, PruductRevies, ProductTags
#
# # class ProductInLine(admin.StackedInline):
# #     model = Product
# class ProductImagesInLine(admin.StackedInline):
#     model = ProductImages
# class ProductReviewsInLine(admin.StackedInline):
#     model = PruductRevies
# class ProductTagsInLine(admin.StackedInline):
#     model = ProductTags
# class CategoryInLine(admin.StackedInline):
#     model = Category
# @admin.register(Product)
# class ProductAdmin(admin.ModelAdmin):
#     inlines = [
#         ProductReviewsInLine,
#         ProductImagesInLine,
#         ProductTagsInLine,
#     ]
# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     inlines = [
#         CategoryInLine,
#     ]
#     list_display = 'parent', 'title'