from django.shortcuts import render, HttpResponse
from datetime import datetime
from .forms import ClienteForm 

# Create your views here.
def saludo(request): 
    #directo al navegador
    return HttpResponse("Hola mundo Django")

def usuario(request):
    nombre="Alan Brito"
    edad=25
    return HttpResponse(f"Hola soy {nombre} y mi edad es {edad} ")
    
def saludo_mejorado(request, nombre, edad):
    return HttpResponse(f"Hola soy {nombre} y mi edad es {edad} ")

#tabla de multiplicacion en una tabla 
def tabla_multiplicacion(request, numero):
    resultado=""
    for i in range(1,11):
        resultado += f"{numero} x {i} = {numero*i} <br>"
    return HttpResponse(f"<h2>Tabla de multiplicar del {numero}</h2><br>{resultado}")

#desplegar a una plantilla html
def saludo2(request):
    datos = {
        'nombre': 'Alan Brito', 
        'edad': 25,
    }
    return render(request, 'saludo.html', datos)

#info del usuario en una plantilla
def info(request):
    datos_usuario = {
        'nombre': 'Alan Brito',
        'edad': 25,
        'profesion': 'Desarrollador',
        'hobbies': ['Programar', 'Leer', 'Correr'],
    }
    return render(request, 'info.html', {'usuario': datos_usuario})

def nuevo_saludo(request, nombre, edad):
    return render(request, 'nuevo_saludo.html',{'nombre' :nombre, 'edad': edad})

def tabla_producto(request, num):
    lista = []
    for i in range(1,11):
        lista.append({'i': i, 'res': i*num})
        #res = f"<tr><td>{num} * {i}</td> <td> = </td><td>{num * i}</td></tr>"
    return render(request,'tabla_multiplicar.html', {'lista':lista, 'num':num})

def formulario_cliente(request):

    datos= None
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        Correo = request.POST.get('Correo')
        anio_nacimiento = request.POST.get('anio_nacimiento')
        edad = datetime.now().year - int(anio_nacimiento)
        pais = request.POST.get('pais')
        datos = {
            'nombre': nombre,
            'Correo': Correo,
            'anio_nacimiento' : anio_nacimiento,
            'edad': edad,
            'pais': pais,
        }
    return render(request, 'formulario.html', {'datos':datos})

def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():

          datos =form.cleaned_data

          return render(request, 'cliente_exito.html', {'datos': datos})
    else:
        inicial = {
            'nombre': '',
            'correo': '',
            'anio_nacimiento': '',
            }
        form = ClienteForm(initial=inicial)
        return render(request, 'cliente_formulario.html', {'datos': datos})    



