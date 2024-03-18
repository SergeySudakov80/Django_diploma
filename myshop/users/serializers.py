
from rest_framework import serializers
from rest_framework.authtoken.models import Token

from rest_framework.serializers import ModelSerializer
from .models import Profile, User


class UserSerializer(ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['first_name', 'username', 'password']
    def create(self, validated_data):
        user = User.objects.create_user(
            first_name=validated_data['first_name'],
            username=validated_data['username'],
            password=validated_data['password'],
        )
        user.set_password(validated_data['password'])
        user.save()
        return user



class ProfileSerializer(UserSerializer):
    class Meta:
        model = Profile
        fields = ('__all__')

