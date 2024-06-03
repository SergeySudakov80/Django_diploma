"""
URL configuration for myshop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from myshop import settings
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from users.views import (
    UserRegistrationView,
    UserProfileAPIView,
    UserLoginView,
    UserLogoutView,
    UserChangePasswordAPIView,
    UserAvatarAPIView,
)
from shopapp.views import (
    CategoryProduct,
    CatalogAPIView,
    PopularAPIView,
    LimitedAPIView,
    BannersAPIView,
    TagsAPIView,
    ProductDetailAPIView,
    ProductReviewsAPIView,
    SaleProductAPIView,
)
from orders.views import (
    BasketAPIView,
    CreateOrdersAPIView,
    DetailOrderAPIView,
    PaymentAPIView,

)

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include('frontend.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/schema/swagger', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger'),
    path('api/sign-up', UserRegistrationView.as_view()),
    path('api/sign-in', UserLoginView.as_view(), name='login'),
    path('api/sign-out', UserLogoutView.as_view()),
    path('api/profile', UserProfileAPIView.as_view(), name='profile'),
    path('api/profile/password', UserChangePasswordAPIView.as_view()),
    path('api/profile/avatar', UserAvatarAPIView.as_view()),
    path('api/categories', CategoryProduct.as_view()),
    path('api/catalog', CatalogAPIView.as_view()),
    path('api/banners', BannersAPIView.as_view()),
    path('api/sale', SaleProductAPIView.as_view()),
    path('api/sales', SaleProductAPIView.as_view()),
    path('api/products/popular', PopularAPIView.as_view()),
    path('api/products/limited', LimitedAPIView.as_view()),
    path('api/product/<int:id>', ProductDetailAPIView.as_view()),
    path('api/product/<int:id>/reviews', ProductReviewsAPIView.as_view()),
    path('api/tags', TagsAPIView.as_view()),
    path('api/basket', BasketAPIView.as_view()),
    path('api/orders', CreateOrdersAPIView.as_view()),
    path('api/order/<int:id>', DetailOrderAPIView.as_view()),
    path('api/payment/<int:id>', PaymentAPIView.as_view()),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
