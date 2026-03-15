from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from miyukiApp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.inicio, name='inicio'),
    path('manicure/', views.manicure, name='manicure'),
    path('pedicure/', views.pedicure, name='pedicure'),
    path('pestanas/', views.pestanas, name='pestanas'),
    path('cejas/', views.cejas, name='cejas'),
    path('adicional/', views.adicional, name='adicional'),
    path('buscar/', views.buscar_manicure, name='buscar_manicure'),
    path('formulario/', views.formulario, name='formulario'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)