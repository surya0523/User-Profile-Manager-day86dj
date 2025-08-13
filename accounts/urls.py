from django.urls import path
from . import views  # import views from accounts app

urlpatterns = [
    path('profile/', views.profile_view, name='profile'),   # Example profile page
]
