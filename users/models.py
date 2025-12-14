from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager


class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **rest):
        if not email:
            raise ValueError("Email  cannot be blank!")
        email = self.normalize_email(email) 
        user = self.model(email=email, **rest)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **rest):
        rest.setdefault("is_staff", True)
        rest.setdefault("is_superuser", True)
        return self.create_user(email, password, **rest)


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    USERNAME_FIELD = 'email'

    REQUIRED_FIELDS = []
    objects = UserManager()