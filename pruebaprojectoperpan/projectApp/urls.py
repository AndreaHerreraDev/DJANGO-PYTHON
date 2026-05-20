#se va a importar la funcion de path para usarla
from django.urls import path
from . import views #todas las funciones que tenga


urlpatterns=[
    path('', views.index, name='index'), #aqui ya estamos viendo el fututo
    #vayase a la url, pero vayase a view y llamelo index
    
]