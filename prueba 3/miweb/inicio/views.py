from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'inicio/home.html') 
#cuando este en el home, va  a llamar a la funcion home , cuando se llame va a retornar el archivo que se llama home.html

def about(request):
    return render(request,'inicio/about.html') 

def blog(request):
    return render(request,'inicio/ blog.html') 

def contacto(request):
    return render(request,'inicio/contacto.html') 


