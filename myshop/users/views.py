import json
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import check_password
from django.shortcuts import redirect
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.generics import UpdateAPIView, CreateAPIView, RetrieveUpdateAPIView
from rest_framework.views import APIView
from .serializers import (
    UserSerializer,
    ProfileUpdateSerializer,
    LoginSerializer,
    ChangePasswordSerializer,
    ProfileSerializer,
)
from .models import Profile, User, Avatar


class UserRegistrationView(CreateAPIView):
    """
        Класс для регистрации нового пользователя.
        С post запросом получаем логин, имя и пароль.
    """
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        if list(request.data.values()) == ['']:
            request_data = self.request.data.copy()
            res_request_data = json.loads(list(request_data.keys())[0].replace("'", '"'))
            res_request_data['login'] = res_request_data['username']
            serializer = self.get_serializer(data=res_request_data)

            if serializer.is_valid():
                serializer.save()
                user = authenticate(
                    username=res_request_data['username'],
                    password=res_request_data['password'],
                )
                print(res_request_data)
                login(request, user)
            return Response(request.data)
        else:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                serializer.save()

            return Response(request.data)


class UserLoginView(APIView):
    """
        Класс для аутентификации пользователя.
        На входе получаем username, pasword.
    """
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        if list(request.data.values()) == ['']:
            request_data = self.request.data.copy()
            res_request_data = json.loads(list(request_data.keys())[0].replace("'", '"'))
            username = res_request_data.get('username')
            password = res_request_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                if user.is_active:
                    login(request, user)
                    return Response(status=status.HTTP_200_OK)
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)
        if user is not None:
            if user.is_active:
                login(request, user)
                return Response(status=status.HTTP_200_OK)
            return Response(status=status.HTTP_200_OK)
        return Response(status=status.HTTP_200_OK)


class UserLogoutView(APIView):
    """
        Класс для выхода пользователя из аккаунта.
    """
    permission_classes = [IsAuthenticated]

    def post(self, request):
        logout(request)
        return redirect('login')


class UserProfileAPIView(APIView):
    """
        Класс для работы с профилем пользователя.
        При post-запросе выполняется обновление данных в БД.
        При get-запросе выполняется отображение всех данных
        о пользователе, включая аватар.
    """
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = self.request.user.id
        profile = Profile.objects.get(id=user)
        serializer = ProfileSerializer(instance=profile)
        return Response(serializer.data)

    def post(self, request, *args, **kwargs):
        data = request.data
        user = self.request.user.id
        profile = Profile.objects.get(user_id=user)
        serializer = ProfileUpdateSerializer(profile, data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"msg": "Profile Updated"}, status=200)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UserAvatarAPIView(UpdateAPIView):
    """
        Класс выполняющий сохранение аватара пользователя в БД
        при post-запросе.
    """
    queryset = Profile.objects.all()
    serializer_class = ProfileUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get(self):
        return self.request.user.profile

    def post(self, request, *args, **kwargs):
        size_file = request.FILES['avatar'].size
        user = self.request.user.id
        if not Avatar.objects.filter(pk=user):
            Avatar.objects.create(id=user)
        if size_file < 2097152:
            avatar = Avatar.objects.get(pk=user)
            avatar.image = self.request.FILES['avatar']
            avatar.src = avatar.image
            avatar.alt = self.request.user.username
            avatar.save()
            return Response(status=status.HTTP_200_OK)
        return Response(status=status.HTTP_400_BAD_REQUEST)


class UserChangePasswordAPIView(RetrieveUpdateAPIView):
    """
        Класс выполняющий изменение пароля пользователя.
    """
    queryset = User.objects.all()
    serializer_class = ChangePasswordSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

    def post(self, request, *args, **kwargs):
        data = request.data
        data['password'] = data['currentPassword']
        user = User.objects.filter(id=request.user.id)
        if check_password(data['currentPassword'], user.values()[0]['password']):
            serializer = ChangePasswordSerializer(user, data=data)
            if serializer.is_valid():
                serializer.save()
                return Response({"msg": "Password Updated"}, status=200)
        return Response(status=status.HTTP_400_BAD_REQUEST)
