from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('send-inquiry/', views.send_inquiry, name='send_inquiry'),
    path('gallery/', views.gallery, name='gallery'),
]