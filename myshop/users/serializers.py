
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from .models import Profile, User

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



class ProfileSerializer(UserSerializer):
    class Meta:
        model = Profile
        fields = ('__all__')

