from django.contrib.auth.models import AbstractUser, BaseUserManager, PermissionsMixin
from django.db import models
from myshop import settings

class UserManager(BaseUserManager):
    def create_user(self, username, password, **extra_fields):
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save()
        return user
    def create_superuser(self, username, password, **extra_fields):
        user = self.create_user(username, password, **extra_fields)
        user.is_superuser = True
        user.is_staff = True
        user.save()
        return user

class User(AbstractUser, PermissionsMixin):
    username = models.CharField(db_index=True, max_length=50, unique=True)
    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']
    objects = UserManager()
    def __str__(self):
        return self.username

def user_avatar_directory_path(instans: 'User', filename: str) -> str:
    return 'users/avatar_{pk}/avatar/{filename}'.format(
        pk=instans.user_id,
        filename=filename,
    )
class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    email = models.EmailField()
    phone = models.TextField(max_length=20)
    fullname = models.CharField(max_length=50)
    avatar = models.ImageField(null=True, blank=True, upload_to=user_avatar_directory_path)
    def __str__(self):
        return self.user.username



