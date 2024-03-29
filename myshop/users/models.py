from django.contrib.auth.models import AbstractUser
from django.db import models
from myshop import settings

class User(AbstractUser):
    username = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=50, blank=True, null=False)
    login = models.CharField(max_length=50, blank=True, null=False, unique=True)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.login

# def user_avatar_directory_path(instans: 'User', filename: str) -> str:
#     return 'users/avatar_{pk}/avatar/{filename}'.format(
#         pk=instans.user_id,
#         filename=filename,
#     )
class Profile(models.Model):
    user = models.OneToOneField(User, related_name='profile', on_delete=models.CASCADE)
    email = models.EmailField(blank=True)
    phone = models.TextField(max_length=20)
    fullName = models.CharField(max_length=50)
    #
    def __str__(self):
        return self.user.username

class Avatar(models.Model):
    src = models.CharField(max_length=50)
    alt = models.CharField(max_length=50)
    image = models.ImageField(null=True, blank=True, upload_to='image/png/')
    profile = models.ForeignKey(Profile, related_name='avatar', on_delete=models.CASCADE)



