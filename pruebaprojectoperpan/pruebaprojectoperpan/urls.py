"""
URL configuration for pruebaprojectoperpan project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
#from pruebaprojectoperpan.views import hola_mundo #vayase a la carpeta (pruebaprojectoperpan) e importe hola_mundo

urlpatterns = [
    #path('mundo/', hola_mundo), #va a traer en este caso hola mundo, así se va a llamar la URL que estará arriba
    path('admin/', admin.site.urls),
    path('', include("projectApp.urls")), 
    #todo lo quet tenga parentesis es una FUNCIÓN
    #ESO SE LE RAMA EL ENRUTAMIENTO A OS RECURSOS QUE POSTERIORMENTE VAYA A USAR 
]
