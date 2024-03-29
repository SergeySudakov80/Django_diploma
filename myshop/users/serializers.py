from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import Profile, User, Avatar

class UserSerializer(ModelSerializer):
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
    username = serializers.CharField(max_length=50)
    password = serializers.CharField(max_length=50)
    class Meta:
        model = User
        fields = ['username', 'password']

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = 'fullName', 'email', 'phone',
    def update(self, instance, validated_data):
        print(instance, validated_data)
        instance.fullName = validated_data.get('fullName', instance.fullName)
        instance.email = validated_data.get('email', instance.email)
        instance.phone = validated_data.get('phone', instance.phone)
        #instance.avatar = validated_data.get('avatar', instance.avatar)
        instance.save()
        return instance
class ChangePasswordSerializer(serializers.ModelSerializer):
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
class ChangeAvatarSerializer(serializers.ModelSerializer):
    # src = serializers.CharField(max_length=50)
    # alt = serializers.CharField(max_length=50)
    #image = serializers.ImageField(allow_null=True, max_length=100, required=False)
    class Meta:
        model = Avatar
        fields = 'image',
    def update(self, instance, validated_data):
        print(instance, validated_data)
        instance.image = validated_data.get('avatar', instance.image)
        # instance.src = validated_data.get('src', instance.src)
        # instance.alt = validated_data.get('alt', instance.alt)
        instance.save()
        return instance
