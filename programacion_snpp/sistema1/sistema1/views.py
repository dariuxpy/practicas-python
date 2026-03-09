from django.http import HttpResponse
from django.contrib.auth.decorators import login_required

def saluda(request):
    mensaje = "Hola mundo"
    return HttpResponse(mensaje)

def fibonacci_hasta_100(request):
    serie = []
    a, b = 0, 1  # inicializamos correctamente

    while a <= 100:
        serie.append(a)
        a, b = b, a + b

    return HttpResponse(" , ".join(map(str, serie)))

@ login_required
def get_saldo(request):
    saldo = 5200
    return HttpResponse(saldo)