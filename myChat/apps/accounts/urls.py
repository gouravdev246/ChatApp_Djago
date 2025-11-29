from django.contrib import admin
from django.urls import path , include
from . import views

urlpatterns = [
    path('' , views.home , name='home' ) ,
    path('accounts/login/' , views.user_login , name='login' ),
    path('accounts/register/' , views.user_registraion , name='register' ),
    path('accounts/logout/' , views.user_logout , name='logout' ),
    path('search/' , views.search , name='search' ),
]
