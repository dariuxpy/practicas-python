from django.urls import path
from .views import *
from django.contrib import admin
urlpatterns = [
    path('admin/', admin.site.urls),
    path('saludo/', saluda),
    path('serie/', fibonacci_hasta_100),
    path('saldo/', get_saldo),
]