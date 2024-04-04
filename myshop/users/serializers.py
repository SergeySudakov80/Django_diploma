from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import Profile, User, Avatar

class UserSerializer(ModelSerializer):
    """
        Запись нового пользователя в БД.
    """
    class Meta:
        model = User
        fields = ['name', 'login', 'password']
        extra_kwargs = {'password': {'write_only': True}}
    def create(self, validated_data):
        user = User.objects.create_user(
            name=validated_data['name'],
            login=validated_data['login'],
            password=validated_data['password'],
            username=validated_data['login'],
        )
        user.set_password(validated_data['password'])
        user.save()
        return User
class LoginSerializer(ModelSerializer):
    """
        Получение данных пользователя из БД.
    """
    username = serializers.CharField(max_length=50)
    password = serializers.CharField(max_length=50)
    class Meta:
        model = User
        fields = ['username', 'password']
class ProfileUpdateSerializer(serializers.ModelSerializer):
    """
        Изменение данных профиля пользователя в БД.
    """
    fullName = serializers.CharField(max_length=50)
    phone = serializers.IntegerField()
    class Meta:
        model = Profile
        fields = 'fullName', 'email', 'phone',
    def update(self, instance, validated_data):
        print(instance, validated_data)
        instance.fullName = validated_data.get('fullName', instance.fullName)
        instance.email = validated_data.get('email', instance.email)
        instance.phone = validated_data.get('phone', instance.phone)
        instance.save()
        return instance
class ChangePasswordSerializer(serializers.ModelSerializer):
    """
        Изменение пароля пользователя.
    """
    currentPassword = serializers.CharField(required=True)
    newPassword = serializers.CharField(required=True)
    password = serializers.CharField(required=True)
    class Meta:
        model = User
        fields = 'password', 'currentPassword', 'newPassword',
    def update(self, instance, validated_data):
        user = instance[0]
        if user.check_password(validated_data['currentPassword']):
            user.set_password(validated_data['newPassword'])
            user.save()
            return user
        return instance
class ProfileSerializer(ModelSerializer):
    """
        Получение всех данных профиля пользователя.
    """
    def to_representation(self, instance):
        avatar = Avatar.objects.filter(pk=instance.id).values()[0]
        return {
            'fullName': instance.fullName,
            'email': instance.email,
            'phone': instance.phone,
            'avatar': {
                'src': 'http://127.0.0.1:8000/users/' + avatar['src'],
                'alt': avatar['alt'],
            },
        }
    class Meta:
        model = Profile
        fields = 'fullName', 'email', 'phone', 'avatar',
