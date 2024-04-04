from django.contrib.auth.models import AbstractUser
from django.db import models
from myshop import settings

class User(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=50, blank=True, null=False)
    login = models.CharField(max_length=50, blank=True, null=False, unique=False)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.login

def user_avatar_directory_path(instans: 'User', filename: str) -> str:
    return 'users/avatar_{pk}/{filename}'.format(
        pk=instans.pk,
        filename=filename,
    )

class Profile(models.Model):
    user = models.OneToOneField(User, related_name='profile', on_delete=models.CASCADE)
    email = models.EmailField(blank=True)
    phone = models.IntegerField(max_length=11)
    fullName = models.CharField(max_length=50)
    def __str__(self):
        return self.user.username
class Avatar(models.Model):
    src = models.ImageField(max_length=50)
    alt = models.CharField(max_length=50)
    image = models.ImageField(null=True, blank=True, upload_to=user_avatar_directory_path)
    profile = models.OneToOneField(Profile, null=True, related_name='avatar', on_delete=models.Count)




