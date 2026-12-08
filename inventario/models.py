from django.db import models


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    codigo_barras = models.CharField('código de barras', max_length=50, unique=True)
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

    @property
    def stock_bajo(self):
        return self.stock <= 5


class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    telefono = models.CharField('teléfono', max_length=20, blank=True)
    correo = models.EmailField(blank=True)
    direccion = models.CharField('dirección', max_length=200, blank=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre
        
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    codigo_barras = models.CharField(max_length=50, unique=True)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    categoria = models.ForeignKey('Categoria', on_delete=models.CASCADE)
    # Nuevo campo para fotografía del producto
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)

    def __str__(self):
        return self.nombre

class MuestraAgua(models.Model):
    fecha = models.DateField(auto_now_add=True)
    ph = models.DecimalField('pH', max_digits=4, decimal_places=2)
    descripcion = models.CharField(max_length=150, blank=True)
    evidencia_fotografica = models.ImageField(upload_to='laboratorio/', null=True, blank=True)

    def __str__(self):
        return f'Muestra {self.fecha} - pH {self.ph}'