from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import Profile

User = get_user_model()

class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile'

class UserAdmin(DjangoUserAdmin):
    inlines = (ProfileInline,)

# Unregister the default User admin and register our extended one
admin.site.unregister(User)
admin.site.register(User, UserAdmin)

# Register Profile if you want a standalone admin
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user',)
