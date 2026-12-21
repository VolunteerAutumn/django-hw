from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from .models import CustomUser

MAX_IMAGE_SIZE = 2 * 1024 * 1024  # 2 MB
ALLOWED_CONTENT_TYPES = ['image/jpeg', 'image/png', 'image/gif', 'image/webp']


class RegisterForm(UserCreationForm):
    image_medium = forms.ImageField(required=True, label='Фото')

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'image_medium')

    def clean_image_medium(self):
        image = self.cleaned_data.get('image_medium')
        if image:
            if image.size > MAX_IMAGE_SIZE:
                raise ValidationError('Файл занадто великий (макс. 2 МБ).')
            if image.content_type not in ALLOWED_CONTENT_TYPES:
                raise ValidationError('Дозволені формати: JPG, PNG, GIF, WEBP.')
        return image