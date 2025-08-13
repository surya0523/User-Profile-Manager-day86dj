from django.db import models
from django.conf import settings

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True,
                               default=getattr(settings, 'DEFAULT_AVATAR_NAME', None))

    def __str__(self):
        return f"{self.user.username}'s profile"

