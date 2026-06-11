from django.urls import path, include
from home import views

path('', views.home,name="home"),