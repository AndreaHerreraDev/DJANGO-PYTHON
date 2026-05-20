from django.shortcuts import HttpResponse
def index(request):
    return HttpResponse("Holaaaa operpan mi app")


# Create your views here.
#por defecto el tiene render ¿que es? Para ejecutar las cosas en pantalla
#funcionamiento de las views en las ARLS