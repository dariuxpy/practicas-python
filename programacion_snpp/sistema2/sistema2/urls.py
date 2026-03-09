from django.urls import path
from sistema2.views import *
from django.contrib import admin
urlpatterns = [
    path('admin/', admin.site.urls),
    path('hoy/', fecha_hora),
    path('ver/<int:num>/', consultar),
    path('index/', plantilla_index),
    path('login/', plantilla_login)
]