from django.shortcuts import render
from django.http import HttpResponse
import datetime


def atrapalo(request):
    return HttpResponse("Atrapalo view is working!")

def date(request):
    now = datetime.datetime.now()
    return HttpResponse(f"Current date and time: {now}")
