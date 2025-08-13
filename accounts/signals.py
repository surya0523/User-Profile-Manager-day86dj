from django.conf import settings
from django.db.models.signals import post_save, post_delete, pre_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import Profile

User = get_user_model()
DEFAULT_AVATAR_NAME = getattr(settings, 'DEFAULT_AVATAR_NAME', 'avatars/default.png')


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Create a Profile automatically when a new User is created.
    """
    if created:
        Profile.objects.create(user=instance)


@receiver(pre_save, sender=Profile)
def delete_old_avatar_on_change(sender, instance, **kwargs):
    """
    When updating a Profile, if the avatar is changed (or removed),
    delete the old file from storage.
    """
    if not instance.pk:
        return  # new profile, nothing to delete

    try:
        old = Profile.objects.get(pk=instance.pk)
    except Profile.DoesNotExist:
        return

    old_avatar = old.avatar
    new_avatar = instance.avatar

    # If old avatar exists and is different from the new one (or new is None)
    if old_avatar and (not new_avatar or old_avatar.name != new_avatar.name):
        if old_avatar.name != DEFAULT_AVATAR_NAME:
            # use the storage backend delete (works with S3, etc.)
            old_avatar.delete(save=False)


@receiver(post_delete, sender=Profile)
def delete_avatar_on_profile_delete(sender, instance, **kwargs):
    """
    When a Profile is deleted, remove the avatar file from storage.
    """
    avatar = instance.avatar
    if avatar and getattr(avatar, 'name', None) and avatar.name != DEFAULT_AVATAR_NAME:
        avatar.delete(save=False)




