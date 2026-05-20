#vamos a tener varias vistas/home/about etc
from django.urls import path
from . import views

urlpatterns = [
    path('',views.home, name='home'),
    path('about/',views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('contacto/', views.blog,name='contacto'),
    #renderizar es mostrar una imagen     
]