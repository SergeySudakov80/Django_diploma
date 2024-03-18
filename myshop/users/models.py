from django.contrib.auth.models import AbstractUser
from django.db import models
from myshop import settings

class User(AbstractUser):
    pass

def user_avatar_directory_path(instans: 'User', filename: str) -> str:
    return 'users/avatar_{pk}/avatar/{filename}'.format(
        pk=instans.user_id,
        filename=filename,
    )
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email = models.EmailField(blank=True)
    phone = models.TextField(max_length=20)
    fullname = models.CharField(max_length=50)
    avatar = models.ImageField(null=True, blank=True, upload_to=user_avatar_directory_path)
    def __str__(self):
        return self.user.username



