from django.db import models
from django.contrib.auth.models import AbstractUser
from blog import settings


class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    is_admin = models.BooleanField(default=False)
    is_user = models.BooleanField(default=True)
    dob = models.DateField()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name", "username", "dob"]

    def __str__(self):
        return self.email


# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=200)

    def __str__(self):
        return self.category_name


class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.FileField(upload_to="blogimg/", null=True, blank=True)
    descriptiom = models.TextField()
    author = models.CharField(max_length=200)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
