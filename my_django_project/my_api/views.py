from django.shortcuts import render
from django.http import JsonResponse

def hello_django(request):
    return JsonResponse({
        "message": "Hello from Django!",
        "framework": "Django",
        "status": "Success"
    })