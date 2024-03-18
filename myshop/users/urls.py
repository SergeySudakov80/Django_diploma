from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users import views
from rest_framework import routers


app_name = 'users'
#
# routers = DefaultRouter()
# routers.register('users', views)
#
# urlpatterns = [
#     path('api/', include(routers.urls)),
#     ]
urlpatterns = [
    #path('auth/', include('rest_framework.urls')),
    #path("sign-up/", views.UserRegistrationAPIView.as_view(), name="create-user"),
    #path("", views.UserAPIView.as_view(), name="user-info"),
    #path("profile/", views.UserProfileAPIView.as_view(), name="user-profile"),
    #path("profile/avatar/", views.UserAvatarAPIView.as_view(), name="user-avatar"),
]
