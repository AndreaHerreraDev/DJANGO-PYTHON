from django.http import HttpResponse

#funcion que muestra el mensaje para el requerimiento cuando se solicita

def hola_mundo(request): #cuando alguien lo solicite, devuelve mensaje
    return HttpResponse("Hola mundo")
