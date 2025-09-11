"""
Aplicación Flask para el sistema de alquiler de bicicletas
app.py
"""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from models import BikeRentalSystem, Cliente
import os
from datetime import datetime

app = Flask(__name__)
#app.secret_key = 'tu-clave-secreta-aqui'  # Cambiar en producción
app.secret_key = 'uFeOOjePKGTREDohZosX'

# Inicializar el sistema
bike_system = BikeRentalSystem()

@app.route('/')
def index():
    """Página principal"""
    stock_disponible = bike_system.obtener_stock_disponible()
    stock_total = bike_system.obtener_stock_total()
    return render_template('index.html', 
                         stock_disponible=stock_disponible, 
                         stock_total=stock_total)

# RUTAS PARA CLIENTES
@app.route('/clientes')
def listar_clientes():
    """Lista todos los clientes"""
    clientes = bike_system.obtener_todos_clientes()
    return render_template('clientes.html', clientes=clientes)

@app.route('/clientes/nuevo', methods=['GET', 'POST'])
def nuevo_cliente():
    """Crear un nuevo cliente"""
    if request.method == 'POST':
        try:
            cliente = Cliente(
                nombre=request.form['nombre'],
                apellidos=request.form['apellidos'],
                dni=request.form['dni'],
                email=request.form['email'],
                telefono=request.form['telefono'],
                numero_tarjeta=request.form['numero_tarjeta']
            )
            
            cliente_id = bike_system.registrar_cliente(cliente)
            flash(f'Cliente registrado exitosamente con ID: {cliente_id}', 'success')
            return redirect(url_for('listar_clientes'))
            
        except ValueError as e:
            flash(str(e), 'error')
        except Exception as e:
            flash('Error al registrar cliente', 'error')
    
    return render_template('nuevo_cliente.html')

@app.route('/clientes/<int:cliente_id>/editar', methods=['GET', 'POST'])
def editar_cliente(cliente_id):
    """Editar un cliente existente"""
    cliente = bike_system.obtener_cliente(cliente_id)
    if not cliente:
        flash('Cliente no encontrado', 'error')
        return redirect(url_for('listar_clientes'))
    
    if request.method == 'POST':
        try:
            datos = {
                'nombre': request.form['nombre'],
                'apellidos': request.form['apellidos'],
                'email': request.form['email'],
                'telefono': request.form['telefono'],
                'numero_tarjeta': request.form['numero_tarjeta']
            }
            
            if bike_system.actualizar_cliente(cliente_id, datos):
                flash('Cliente actualizado exitosamente', 'success')
                return redirect(url_for('listar_clientes'))
            else:
                flash('Error al actualizar cliente', 'error')
                
        except Exception as e:
            flash('Error al actualizar cliente', 'error')
    
    return render_template('editar_cliente.html', cliente=cliente)

# RUTAS PARA INVENTARIO
@app.route('/inventario')
def inventario():
    """Mostrar inventario actual"""
    stock_disponible = bike_system.obtener_stock_disponible()
    stock_total = bike_system.obtener_stock_total()
    alquileres_activos = bike_system.obtener_alquileres_activos()
    
    return render_template('inventario.html', 
                         stock_disponible=stock_disponible,
                         stock_total=stock_total,
                         alquileres_activos=alquileres_activos)

@app.route('/inventario/actualizar', methods=['POST'])
def actualizar_stock():
    """Actualizar el stock total"""
    try:
        nuevo_stock = int(request.form['nuevo_stock'])
        if bike_system.actualizar_stock(nuevo_stock):
            flash(f'Stock actualizado a {nuevo_stock} bicicletas', 'success')
        else:
            flash('No se puede reducir el stock por debajo de las bicicletas alquiladas', 'error')
    except ValueError:
        flash('Stock inválido', 'error')
    except Exception as e:
        flash('Error al actualizar stock', 'error')
    
    return redirect(url_for('inventario'))

# RUTAS PARA ALQUILERES
@app.route('/alquileres')
def listar_alquileres():
    """Lista los alquileres activos"""
    alquileres_activos = bike_system.obtener_alquileres_activos()
    return render_template('alquileres.html', alquileres=alquileres_activos)

@app.route('/alquileres/nuevo', methods=['GET', 'POST'])
def nuevo_alquiler():
    """Crear un nuevo alquiler"""
    if request.method == 'POST':
        try:
            cliente_id = int(request.form['cliente_id'])
            tipo_alquiler = request.form['tipo_alquiler']
            cantidad_bicis = int(request.form['cantidad_bicis'])
            es_familiar = 'es_familiar' in request.form
            
            alquiler_id = bike_system.crear_alquiler(
                cliente_id, tipo_alquiler, cantidad_bicis, es_familiar
            )
            
            flash(f'Alquiler creado exitosamente con ID: {alquiler_id}', 'success')
            return redirect(url_for('listar_alquileres'))
            
        except ValueError as e:
            flash(str(e), 'error')
        except Exception as e:
            flash('Error al crear alquiler', 'error')
    
    # Obtener datos para el formulario
    clientes = bike_system.obtener_todos_clientes()
    stock_disponible = bike_system.obtener_stock_disponible()
    precios = bike_system.precios
    
    return render_template('nuevo_alquiler.html', 
                         clientes=clientes, 
                         stock_disponible=stock_disponible,
                         precios=precios)

@app.route('/alquileres/<int:alquiler_id>/devolver', methods=['POST'])
def devolver_alquiler(alquiler_id):
    """Devolver bicicletas y generar factura"""
    try:
        factura = bike_system.devolver_bicicletas(alquiler_id)
        if factura:
            flash(f'Bicicletas devueltas. Factura generada: {factura.numero_factura}', 'success')
        else:
            flash('Error: Alquiler no encontrado o ya devuelto', 'error')
    except Exception as e:
        flash('Error al procesar la devolución', 'error')
    
    return redirect(url_for('listar_alquileres'))

# API ENDPOINTS
@app.route('/api/stock')
def api_stock():
    """API: Obtener stock disponible"""
    return jsonify({
        'stock_disponible': bike_system.obtener_stock_disponible(),
        'stock_total': bike_system.obtener_stock_total()
    })

@app.route('/api/calcular-precio')
def api_calcular_precio():
    """API: Calcular precio de alquiler"""
    try:
        tipo = request.args.get('tipo')
        cantidad = int(request.args.get('cantidad', 1))
        es_familiar = request.args.get('familiar', 'false').lower() == 'true'
        
        precio_total, descuento = bike_system.calcular_precio_alquiler(tipo, cantidad, es_familiar)
        precio_unitario = bike_system.precios.get(tipo, 0)
        
        return jsonify({
            'precio_unitario': precio_unitario,
            'precio_total': precio_total,
            'descuento': descuento,
            'precio_original': precio_unitario * cantidad
        })
    except (ValueError, TypeError):
        return jsonify({'error': 'Parámetros inválidos'}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)