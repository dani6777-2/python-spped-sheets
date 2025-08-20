from django.shortcuts import render
from django.http import HttpResponse


def despedida(request):
    return HttpResponse("Adios, mundo! Desde Bajoterra App")