import json

from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.generics import UpdateAPIView, CreateAPIView, get_object_or_404, RetrieveUpdateAPIView
from rest_framework.views import APIView
from .serializers import (
    UserSerializer,
    ProfileSerializer,
    LoginSerializer,
    ChangePasswordSerializer,
    ChangeAvatarSerializer,
)
from .models import Profile, User, Avatar


class UserRegistrationView(CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [AllowAny]
    def post(self, request, *args, **kwargs):
        if list(request.data.values()) == ['']:
            request_data = self.request.data.copy()
            res_request_data = json.loads(list(request_data.keys())[0].replace("'",'"'))
            res_request_data['login'] = res_request_data['username']
            serializer = self.get_serializer(data=res_request_data)
            if serializer.is_valid():
                serializer.save()
            return Response(request.data)
        else:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
            return Response(request.data)


class UserLoginView(APIView):
    serializer_class = LoginSerializer
    def post(self, request, *args, **kwargs):
        if list(request.data.values()) == ['']:
            request_data = self.request.data.copy()
            res_request_data = json.loads(list(request_data.keys())[0].replace("'", '"'))
            username = res_request_data.get('username')
            password = res_request_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                print(username)
                if user.is_active:
                    login(request, user)
                    return Response(status=status.HTTP_200_OK)
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            if user.is_active:
                login(request, user)
                print(username)
                return Response(status=status.HTTP_200_OK)
            return Response(status=status.HTTP_200_OK)
        return Response(status=status.HTTP_200_OK)

class UserLogoutView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request):
        logout(request)
        return redirect('login')

class UserProfileAPIView(RetrieveUpdateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]
    def get_object(self):
        return self.request.user.profile
    def post(self, request, *args, **kwargs):
        data = request.data
        print(data)
        user = self.request.user.id
        profile = Profile.objects.get(pk=user)
        print(profile)
        serializer = ProfileSerializer(profile, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Profile Updated"}, status=200)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class UserChangePasswordAPIView(RetrieveUpdateAPIView):
    queryset = User.objects.all()
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]
    def get_object(self):
        return self.request.user
    def post(self, request, *args, **kwargs):
        data = request.data
        data['password'] = data['currentPassword']
        user = User.objects.filter(id=request.user.id)
        serializer = ChangePasswordSerializer(user, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Password Updated"}, status=200)
        return Response(status=status.HTTP_400_BAD_REQUEST)
class UserAvatarAPIView(RetrieveUpdateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ChangeAvatarSerializer
    permission_classes = [IsAuthenticated]
    def get_object(self):
        return self.request.user.profile
    def post(self, request, *args, **kwargs):
        print(request.data)
        print(self.request.user.id)
        size_file = request.FILES['avatar'].size
        user = self.request.user.id
        if size_file < 2097152:
            if not Avatar.objects.filter(id=user):
                Avatar.objects.create(pk=user, profile_id=user)
            avatar = Avatar.objects.get(pk=user)
            # avatar.image = request.FILES['avatar']
            # avatar.src = avatar.image
            # print(avatar.image)
            serializer = ChangeAvatarSerializer(avatar, data=request.FILES)
            print(request.FILES)
            if serializer.is_valid():
                serializer.save()
                return Response({"msg": "Avatar Updated"}, status=200)
        return Response(status=status.HTTP_400_BAD_REQUEST)
