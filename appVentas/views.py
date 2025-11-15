from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.http import HttpResponseForbidden
from .models import Cliente, Tienda, Compra
from .forms import ClienteForm, TiendaForm, CompraForm

# ---- VISTA HOME ----
def home(request):
    return render(request, 'index.html')

# ---- LOGOUT PERSONALIZADO ----
def custom_logout(request):
    logout(request)
    return redirect('login')

# ---- FUNCIÓN DE PERMISOS SIMPLE ----
def puede_editar(user):
    return user.is_authenticated and user.username == 'admin'

# ---- CLIENTES ----
@login_required
def listar_clientes(request):
    clientes = Cliente.objects.all()
    return render(request, 'listar_clientes.html', {
        'clientes': clientes,
        'puede_editar': puede_editar(request.user)
    })

@login_required
def nuevo_cliente(request):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para crear clientes")
    
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'nuevo_cliente.html', {'form': form})

@login_required
def actualizar_cliente(request, id):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para editar clientes")
    
    cliente = get_object_or_404(Cliente, id_cliente=id)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            return redirect('lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'actualizar_cliente.html', {'form': form})

@login_required
def eliminar_cliente(request, id):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para eliminar clientes")
    
    cliente = get_object_or_404(Cliente, id_cliente=id)
    if request.method == 'POST':
        cliente.delete()
        return redirect('lista_clientes')
    return render(request, 'eliminar_cliente.html', {'cliente': cliente})

# ---- TIENDAS ----
@login_required
def listar_tiendas(request):
    tiendas = Tienda.objects.all()
    return render(request, 'listar_tiendas.html', {
        'tiendas': tiendas,
        'puede_editar': puede_editar(request.user)
    })

@login_required
def nueva_tienda(request):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para crear tiendas")
    
    if request.method == 'POST':
        form = TiendaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_tiendas')
    else:
        form = TiendaForm()
    return render(request, 'nueva_tienda.html', {'form': form})

@login_required
def actualizar_tienda(request, id):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para editar tiendas")
    
    tienda = get_object_or_404(Tienda, id_tienda=id)
    if request.method == 'POST':
        form = TiendaForm(request.POST, instance=tienda)
        if form.is_valid():
            form.save()
            return redirect('lista_tiendas')
    else:
        form = TiendaForm(instance=tienda)
    return render(request, 'actualizar_tienda.html', {'form': form})

@login_required
def eliminar_tienda(request, id):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para eliminar tiendas")
    
    tienda = get_object_or_404(Tienda, id_tienda=id)
    if request.method == 'POST':
        tienda.delete()
        return redirect('lista_tiendas')
    return render(request, 'eliminar_tienda.html', {'tienda': tienda})

# ---- COMPRAS ----
@login_required
def listar_compras(request):
    compras = Compra.objects.select_related("cliente", "tienda").all()
    return render(request, "listado_compras.html", {
        "compras": compras,
        'puede_editar': puede_editar(request.user)
    })

@login_required
def crear_compra(request):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para crear compras")
    
    if request.method == "POST":
        form = CompraForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_compras")
    else:
        form = CompraForm()
    return render(request, "crear_compra.html", {"form": form})

@login_required
def actualizar_compra(request, id):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para editar compras")
    
    compra = get_object_or_404(Compra, id_compra=id)
    if request.method == "POST":
        form = CompraForm(request.POST, instance=compra)
        if form.is_valid():
            form.save()
            return redirect("lista_compras")
    else:
        form = CompraForm(instance=compra)
    return render(request, "actualizar_compra.html", {"form": form})

@login_required
def eliminar_compra(request, id):
    if not puede_editar(request.user):
        return HttpResponseForbidden("No tienes permisos para eliminar compras")
    
    compra = get_object_or_404(Compra, id_compra=id)
    if request.method == "POST":
        compra.delete()
        return redirect("lista_compras")
    return render(request, "eliminar_compra.html", {"compra": compra})