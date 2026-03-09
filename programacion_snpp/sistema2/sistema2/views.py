from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render
from datetime import datetime

NUMEROS = [45, 30, 200]


def consultar(request, num):
    if num in NUMEROS:
        mensaje = "El número existe en la lista"
    else:
        mensaje = "El número no existe en la lista"

    return HttpResponse(mensaje)


def fecha_hora(request):
    ahora = datetime.now()
    html = f"<h1>Hoy es {ahora}</h1>"
    return HttpResponse(html)


def plantilla_index(request):
    plantilla = loader.get_template("index.html")
    documento = plantilla.render()
    return HttpResponse(documento)


def plantilla_login(request):
    return render(request, "login.html")


def lista_numeros(request):
    numeros = [10, 20, 30, 40, 50]

    contexto = {
        "numeros": numeros
    }

    return render(request, "numeros.html", contexto)