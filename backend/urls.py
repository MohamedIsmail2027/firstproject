from django.urls import path
from .views import *
urlpatterns = [
    path('home',home),
    path('about',about),
    path('contact',contact),
    path('services',services),
]
