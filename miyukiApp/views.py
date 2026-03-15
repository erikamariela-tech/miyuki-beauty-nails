import re

from django.shortcuts import render
from django.http import HttpResponse
from django.core.mail import send_mail
from django.conf import settings
from miyukiApp.models import Manicure, Pedicure, Pestanas, Cejas, Adicional

def inicio(request):
    query = request.GET.get('q', '')
    if query:
        manicures = Manicure.objects.filter(nombre__icontains=query)
        pedicures = Pedicure.objects.filter(nombre__icontains=query)
        pestanas = Pestanas.objects.filter(nombre__icontains=query)
        cejas = Cejas.objects.filter(nombre__icontains=query)
        adicionales = Adicional.objects.filter(nombre__icontains=query)
        mostrar_resultados = True
    else:
        manicures = pedicures = pestanas = cejas = adicionales = []
        mostrar_resultados = False

    return render(request, 'inicio.html', {
        "proyecto": "Mi Proyecto",
        "query": query,
        "manicures": manicures,
        "pedicures": pedicures,
        "pestanas": pestanas,
        "cejas": cejas,
        "adicionales": adicionales,
        "mostrar_resultados": mostrar_resultados,
    })
def manicure(request):
    manicures = Manicure.objects.all()
    return render(request, 'manicure.html', {"manicures": manicures})

def pedicure(request):
    pedicures = Pedicure.objects.all()
    return render(request, 'pedicure.html', {"pedicures": pedicures})

def pestanas(request):
    pestanas = Pestanas.objects.all()
    return render(request, 'pestanas.html', {"pestanas": pestanas})

def cejas(request):
    cejas = Cejas.objects.all()
    return render(request, 'cejas.html', {"cejas": cejas})

def adicional(request):
    adicionales = Adicional.objects.all()
    return render(request, 'adicional.html', {"adicionales": adicionales})

def buscar_manicure(request):
    query = request.GET.get("sbd","").strip()
    message = None
    image_error = None
    manicure = []

    if query:
        manicure = Manicure.objects.filter(nombre__icontains=query)

        if not manicure:
            message = "No se encontraron resultados para tu búsqueda."
            image_error = "https://cdn-icons-png.flaticon.com/512/2748/2748558.png"

        else:
            message = "No has ingresado ningún término de búsqueda."
            image_error = "/media/mensaje_error/robot.png"
        return render(request, "manicure.html", {
            "manicures": manicure,
            "message": message,
            "image_error": image_error
        })
    
def formulario(request):
    if request.method == "POST":
        subject = request.POST.get("nombre")
        email_from = settings.EMAIL_HOST_USER
        message = request.POST["mensaje"]+" "+request.POST["email"]
        recipient_list = ["erikamariela_@hotmail.com"] 
        send_mail(subject, message, email_from, recipient_list)
        return render(request, "gracias.html",)
    return render(request, "formulario.html")