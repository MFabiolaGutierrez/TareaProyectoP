from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # PÁGINA PRINCIPAL
    path('', views.home, name='index'),
    
    # AUTENTICACIÓN
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', views.custom_logout, name='logout'),
    
    # CLIENTES
    path('clientes/', views.listar_clientes, name='lista_clientes'),
    path('nuevo_cliente/', views.nuevo_cliente, name='crear_cliente'),
    path('actualizar_cliente/<int:id>/', views.actualizar_cliente, name='actualizar_cliente'),
    path('eliminar_cliente/<int:id>/', views.eliminar_cliente, name='eliminar_cliente'),

    # TIENDAS
    path('tiendas/', views.listar_tiendas, name='lista_tiendas'),
    path('nueva_tienda/', views.nueva_tienda, name='crear_tienda'),
    path('actualizar_tienda/<int:id>/', views.actualizar_tienda, name='actualizar_tienda'),
    path('eliminar_tienda/<int:id>/', views.eliminar_tienda, name='eliminar_tienda'),
    
    # COMPRAS
    path('compras/', views.listar_compras, name='lista_compras'),
    path('compras/nueva/', views.crear_compra, name='crear_compra'),
    path('compras/editar/<int:id>/', views.actualizar_compra, name='actualizar_compra'),
    path('compras/eliminar/<int:id>/', views.eliminar_compra, name='eliminar_compra'),
]