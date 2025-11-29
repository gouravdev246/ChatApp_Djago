from django.contrib import admin
from django.urls import path , include
from . import views

urlpatterns = [
    path('<str:username>/' , views.Chatroom , name='chatroom'),
    path('<str:username>/get_messages/' , views.get_messgae , name='get_messages'),

]