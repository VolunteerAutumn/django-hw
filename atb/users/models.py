from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    image_small = models.ImageField(upload_to='avatars/small/', blank=True, null=True)
    image_medium = models.ImageField(upload_to='avatars/medium/', blank=True, null=True)
    image_large = models.ImageField(upload_to='avatars/large/', blank=True, null=True)

    def __str__(self):
        return self.email