#!/usr/bin/env python3
"""
Script de inicialización del proyecto
Crea las carpetas necesarias y la base de datos
"""

import os
from models import BikeRentalSystem

def init_project():
    """Inicializa la estructura del proyecto"""
    
    # Crear carpeta templates si no existe
    if not os.path.exists('templates'):
        os.makedirs('templates')
        print("✓ Carpeta 'templates' creada")
    
    # Crear carpeta static si no existe
    if not os.path.exists('static'):
        os.makedirs('static')
        os.makedirs('static/css')
        os.makedirs('static/js')
        os.makedirs('static/images')
        print("✓ Carpetas 'static' creadas")
    
    # Inicializar base de datos
    try:
        bike_system = BikeRentalSystem()
        print("✓ Base de datos inicializada correctamente")
        
        # Verificar stock inicial
        stock = bike_system.obtener_stock_disponible()
        print(f"✓ Stock inicial: {stock} bicicletas")
        
        # Verificar clientes de prueba
        clientes = bike_system.obtener_todos_clientes()
        print(f"✓ Clientes de prueba: {len(clientes)} registrados")
        
    except Exception as e:
        print(f"✗ Error al inicializar base de datos: {e}")
        return False
    
    print("\n🚀 Proyecto inicializado correctamente!")
    print("Para ejecutar la aplicación:")
    print("1. Copia todos los archivos HTML en la carpeta 'templates/'")
    print("2. Ejecuta: python app.py")
    print("3. Abre http://localhost:5000 en tu navegador")
    
    return True

if __name__ == '__main__':
    init_project()
