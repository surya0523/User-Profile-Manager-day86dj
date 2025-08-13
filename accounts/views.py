from django.shortcuts import render
from django.http import HttpResponse

def home_view(request):
    return HttpResponse("<h1>Welcome to the Home Page</h1>")

def profile_view(request):
    return HttpResponse("<h1>This is the Profile Page</h1>")




