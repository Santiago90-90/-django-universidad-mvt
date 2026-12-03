from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .forms import ProductoForm, ClienteForm
from .models import Producto, Cliente


def avisar_stock_bajo(request, producto):
    if producto.stock_bajo:
        messages.warning(
            request,
            f'¡Atención! A {producto.nombre} le quedan solo {producto.stock} piezas.'
        )


# ---------- PRODUCTOS ----------

class ProductoListView(ListView):          # Público: no requiere login
    model = Producto
    template_name = 'inventario/producto_list.html'
    context_object_name = 'productos'
    paginate_by = 6

    def get_queryset(self):
        queryset = Producto.objects.select_related('categoria')
        q = self.request.GET.get('q', '').strip()
        if q:
            queryset = queryset.filter(
                Q(nombre__icontains=q)
                | Q(codigo_barras__icontains=q)
                | Q(categoria__nombre__icontains=q)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '').strip()
        return context


class ProductoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'inventario/form.html'
    success_url = reverse_lazy('producto_lista')
    success_message = '¡Producto %(nombre)s registrado correctamente!'
    extra_context = {'titulo': 'Nuevo producto'}

    def form_valid(self, form):
        response = super().form_valid(form)
        avisar_stock_bajo(self.request, self.object)
        return response


class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'inventario/form.html'
    success_url = reverse_lazy('producto_lista')
    extra_context = {'titulo': 'Editar producto'}

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.info(self.request, f'¡Precios/Stock de {self.object.nombre} actualizados!')
        avisar_stock_bajo(self.request, self.object)
        return response


class ProductoDeleteView(LoginRequiredMixin, DeleteView):
    model = Producto
    template_name = 'inventario/confirm_delete.html'
    success_url = reverse_lazy('producto_lista')

    def form_valid(self, form):
        messages.warning(
            self.request,
            f'El producto {self.object.nombre} fue retirado del inventario.'
        )
        return super().form_valid(form)


# ---------- CLIENTES ----------

class ClienteListView(LoginRequiredMixin, ListView):
    model = Cliente
    template_name = 'inventario/cliente_list.html'
    context_object_name = 'clientes'


class ClienteCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'inventario/form.html'
    success_url = reverse_lazy('cliente_lista')
    success_message = '¡Cliente %(nombre)s registrado correctamente!'
    extra_context = {'titulo': 'Nuevo cliente'}


class ClienteUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Cliente
    form_class = ClienteForm
    template_name = 'inventario/form.html'
    success_url = reverse_lazy('cliente_lista')
    success_message = '¡Datos de %(nombre)s actualizados!'
    extra_context = {'titulo': 'Editar cliente'}


class ClienteDeleteView(LoginRequiredMixin, DeleteView):
    model = Cliente
    template_name = 'inventario/confirm_delete.html'
    success_url = reverse_lazy('cliente_lista')

    def form_valid(self, form):
        messages.warning(self.request, f'El cliente {self.object.nombre} fue eliminado.')
        return super().form_valid(form)