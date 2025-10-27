from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Producto, CarritoItem

def productos_view(request):
    productos = Producto.objects.all()
    categorias = Producto.CATEGORIAS
    return render(request, 'productos.html', {
        'productos': productos,
        'categorias': categorias
    })

def categoria_view(request, categoria):
    productos = Producto.objects.filter(categoria=categoria)
    categoria_nombre = dict(Producto.CATEGORIAS).get(categoria, "Categoría")
    return render(request, 'categoria.html', {
        'productos': productos,
        'categoria_nombre': categoria_nombre
    })

@login_required
def agregar_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    carrito_item, creado = CarritoItem.objects.get_or_create(
        usuario=request.user,
        producto=producto
    )
    if not creado:
        carrito_item.cantidad += 1
    carrito_item.save()
    return redirect('productos')

@login_required
def ver_carrito(request):
    carrito = CarritoItem.objects.filter(usuario=request.user)
    total_sin_igv = sum(item.subtotal for item in carrito)
    total_con_igv = total_sin_igv * 1.18
    return render(request, 'carrito.html', {
        'carrito': carrito,
        'total_sin_igv': total_sin_igv,
        'total_con_igv': total_con_igv
    })
