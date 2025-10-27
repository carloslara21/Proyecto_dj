from django.db import models
from django.contrib.auth.models import User

# --- MODELO CLIENTE ---
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField()
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return self.nombre


# --- MODELO PRODUCTO ---
class Producto(models.Model):
    CATEGORIAS = [
        ('TV_AUDIO', 'TV, Video y Audio'),
        ('ABARROTES', 'Abarrotes'),
        ('FRUTAS_VERDURAS', 'Frutas y Verduras'),
        ('CELULARES', 'Celulares y Accesorios'),
    ]

    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    categoria = models.CharField(max_length=30, choices=CATEGORIAS)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)

    def __str__(self):
        return self.nombre

    @property
    def agotado(self):
        return self.stock <= 0


# --- MODELO CARRITO ---
class CarritoItem(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)

    @property
    def subtotal(self):
        return self.cantidad * self.producto.precio

    def __str__(self):
        return f"{self.producto.nombre} ({self.cantidad})"
