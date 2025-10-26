from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Producto
from .forms import ClienteForm

from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import ClienteForm

from django.shortcuts import render

def menu_principal(request):
    return render(request, 'usuarios/menu_principal.html')

# Listar clientes
def lista_clientes(request):
    query = request.GET.get('q')  # Obtenemos el valor del input de búsqueda
    if query:
        # Filtramos por nombre, correo o teléfono
        clientes = Cliente.objects.filter(
            nombre__icontains=query
        ) | Cliente.objects.filter(
            correo__icontains=query
        ) | Cliente.objects.filter(
            telefono__icontains=query
        )
    else:
        clientes = Cliente.objects.all()
    
    return render(request, 'usuarios/lista_clientes.html', {'clientes': clientes, 'query': query})

# Crear cliente
def crear_cliente(request):
    if request.method == 'POST':
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            # Agregar mensaje de éxito
            messages.success(request, 'Cliente creado exitosamente.')
            return redirect('lista_clientes')
    else:
        form = ClienteForm()
    return render(request, 'usuarios/crear_cliente.html', {'form': form})

# Editar cliente
def editar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            # Mensaje de éxito
            messages.success(request, 'Cliente actualizado exitosamente.')
            return redirect('lista_clientes')
    else:
        form = ClienteForm(instance=cliente)
    return render(request, 'usuarios/editar_cliente.html', {'form': form})

# Eliminar cliente
def eliminar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.delete()
        # Mensaje de éxito
        messages.success(request, 'Cliente eliminado exitosamente.')
        return redirect('lista_clientes')
    return render(request, 'usuarios/eliminar_cliente.html', {'cliente': cliente})    

def productos(request):
    # Aquí puedes pasar contexto si quieres
    return render(request, 'usuarios/productos.html') 

def productos(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        precio = request.POST.get('precio')
        stock = request.POST.get('stock')
        if nombre and precio and stock:
            Producto.objects.create(
                nombre=nombre,
                precio=precio,
                stock=stock
            )
        return redirect('productos')  # Recarga la página
    productos = Producto.objects.all()
    return render(request, 'usuarios/productos.html', {'productos': productos})



 
