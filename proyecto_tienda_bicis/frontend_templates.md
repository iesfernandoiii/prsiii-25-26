# Templates HTML Adicionales

## templates/clientes.html
```html
{% extends "base.html" %}

{% block title %}Clientes - Sistema de Alquiler{% endblock %}

{% block content %}
<div class="d-flex justify-content-between align-items-center mb-4">
    <h2><i class="fas fa-users me-2"></i>Gestión de Clientes</h2>
    <a href="{{ url_for('nuevo_cliente') }}" class="btn btn-success">
        <i class="fas fa-plus me-2"></i>Nuevo Cliente
    </a>
</div>

<div class="card">
    <div class="card-header">
        <h5 class="mb-0">Lista de Clientes Registrados</h5>
    </div>
    <div class="card-body">
        {% if clientes %}
        <div class="table-responsive">
            <table class="table table-hover">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Nombre</th>
                        <th>DNI</th>
                        <th>Email</th>
                        <th>Teléfono</th>
                        <th>Fecha Registro</th>
                        <th>Acciones</th>
                    </tr>
                </thead>
                <tbody>
                    {% for cliente in clientes %}
                    <tr>
                        <td><span class="badge bg-primary">{{ cliente.id }}</span></td>
                        <td>{{ cliente.nombre }} {{ cliente.apellidos }}</td>
                        <td>{{ cliente.dni }}</td>
                        <td>{{ cliente.email }}</td>
                        <td>{{ cliente.telefono }}</td>
                        <td>{{ cliente.fecha_registro.strftime('%d/%m/%Y') if cliente.fecha_registro else 'N/A' }}</td>
                        <td>
                            <a href="{{ url_for('editar_cliente', cliente_id=cliente.id) }}" 
                               class="btn btn-sm btn-primary">
                                <i class="fas fa-edit"></i>
                            </a>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% else %}
        <div class="text-center py-5">
            <i class="fas fa-users fa-3x text-muted mb-3"></i>
            <h5 class="text-muted">No hay clientes registrados</h5>
            <p class="text-muted">Comienza registrando tu primer cliente</p>
        </div>
        {% endif %}
    </div>
</div>
{% endblock %}
```

## templates/nuevo_cliente.html
```html
{% extends "base.html" %}

{% block title %}Nuevo Cliente - Sistema de Alquiler{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-lg-8">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0"><i class="fas fa-user-plus me-2"></i>Registrar Nuevo Cliente</h5>
            </div>
            <div class="card-body">
                <form method="POST">
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="nombre" class="form-label">Nombre *</label>
                            <input type="text" class="form-control" id="nombre" name="nombre" required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="apellidos" class="form-label">Apellidos *</label>
                            <input type="text" class="form-control" id="apellidos" name="apellidos" required>
                        </div>
                    </div>
                    
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="dni" class="form-label">DNI *</label>
                            <input type="text" class="form-control" id="dni" name="dni" required 
                                   pattern="[0-9]{8}[A-Za-z]{1}" placeholder="12345678A">
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="telefono" class="form-label">Teléfono</label>
                            <input type="tel" class="form-control" id="telefono" name="telefono"
                                   placeholder="600123456">
                        </div>
                    </div>
                    
                    <div class="mb-3">
                        <label for="email" class="form-label">Email</label>
                        <input type="email" class="form-control" id="email" name="email"
                               placeholder="cliente@email.com">
                    </div>
                    
                    <div class="mb-3">
                        <label for="numero_tarjeta" class="form-label">Número de Tarjeta *</label>
                        <input type="text" class="form-control" id="numero_tarjeta" name="numero_tarjeta" required
                               pattern="[0-9]{16}" placeholder="1234567890123456">
                    </div>
                    
                    <div class="d-flex justify-content-between">
                        <a href="{{ url_for('listar_clientes') }}" class="btn btn-secondary">
                            <i class="fas fa-arrow-left me-2"></i>Volver
                        </a>
                        <button type="submit" class="btn btn-primary">
                            <i class="fas fa-save me-2"></i>Registrar Cliente
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

## templates/nuevo_alquiler.html
```html
{% extends "base.html" %}

{% block title %}Nuevo Alquiler - Sistema de Alquiler{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-lg-8">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0"><i class="fas fa-plus me-2"></i>Crear Nuevo Alquiler</h5>
            </div>
            <div class="card-body">
                <form method="POST" id="alquilerForm">
                    <div class="mb-3">
                        <label for="cliente_id" class="form-label">Cliente *</label>
                        <select class="form-select" id="cliente_id" name="cliente_id" required>
                            <option value="">Seleccionar cliente...</option>
                            {% for cliente in clientes %}
                            <option value="{{ cliente.id }}">
                                {{ cliente.nombre }} {{ cliente.apellidos }} - {{ cliente.dni }}
                            </option>
                            {% endfor %}
                        </select>
                    </div>
                    
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="tipo_alquiler" class="form-label">Tipo de Alquiler *</label>
                            <select class="form-select" id="tipo_alquiler" name="tipo_alquiler" required>
                                <option value="">Seleccionar tipo...</option>
                                <option value="hora">Por Hora ({{ precios.hora }}€/hora)</option>
                                <option value="dia">Por Día ({{ precios.dia }}€/día)</option>
                                <option value="semana">Por Semana ({{ precios.semana }}€/semana)</option>
                            </select>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="cantidad_bicis" class="form-label">Cantidad de Bicicletas *</label>
                            <input type="number" class="form-control" id="cantidad_bicis" name="cantidad_bicis" 
                                   min="1" max="{{ stock_disponible }}" required>
                            <div class="form-text">Disponible: {{ stock_disponible }} bicicletas</div>
                        </div>
                    </div>
                    
                    <div class="mb-3">
                        <div class="form-check">
                            <input class="form-check-input" type="checkbox" id="es_familiar" name="es_familiar">
                            <label class="form-check-label" for="es_familiar">
                                <strong>Alquiler Familiar</strong> (30% descuento, 3-5 bicicletas)
                            </label>
                        </div>
                    </div>
                    
                    <div class="card bg-light mb-3" id="resumen_precio" style="display: none;">
                        <div class="card-body">
                            <h6>Resumen del Precio:</h6>
                            <div id="detalles_precio"></div>
                        </div>
                    </div>
                    
                    <div class="d-flex justify-content-between">
                        <a href="{{ url_for('listar_alquileres') }}" class="btn btn-secondary">
                            <i class="fas fa-arrow-left me-2"></i>Volver
                        </a>
                        <button type="submit" class="btn btn-primary">
                            <i class="fas fa-bicycle me-2"></i>Crear Alquiler
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}

{% block scripts %}
<script>
document.addEventListener('DOMContentLoaded', function() {
    const tipoSelect = document.getElementById('tipo_alquiler');
    const cantidadInput = document.getElementById('cantidad_bicis');
    const familiarCheck = document.getElementById('es_familiar');
    const resumenDiv = document.getElementById('resumen_precio');
    const detallesDiv = document.getElementById('detalles_precio');

    function actualizarPrecio() {
        const tipo = tipoSelect.value;
        const cantidad = parseInt(cantidadInput.value) || 0;
        const esFamiliar = familiarCheck.checked;

        if (tipo && cantidad > 0) {
            fetch(`/api/calcular-precio?tipo=${tipo}&cantidad=${cantidad}&familiar=${esFamiliar}`)
                .then(response => response.json())
                .then(data => {
                    if (data.error) {
                        resumenDiv.style.display = 'none';
                        return;
                    }

                    let html = `
                        <div class="row">
                            <div class="col-6">Precio unitario:</div>
                            <div class="col-6 text-end">${data.precio_unitario}€</div>
                        </div>
                        <div class="row">
                            <div class="col-6">Cantidad:</div>
                            <div class="col-6 text-end">${cantidad}</div>
                        </div>
                        <div class="row">
                            <div class="col-6">Subtotal:</div>
                            <div class="col-6 text-end">${data.precio_original}€</div>
                        </div>
                    `;

                    if (data.descuento > 0) {
                        html += `
                            <div class="row text-success">
                                <div class="col-6">Descuento familiar:</div>
                                <div class="col-6 text-end">-${data.descuento.toFixed(2)}€</div>
                            </div>
                        `;
                    }

                    html += `
                        <hr>
                        <div class="row fw-bold">
                            <div class="col-6">Total:</div>
                            <div class="col-6 text-end">${data.precio_total.toFixed(2)}€</div>
                        </div>
                    `;

                    detallesDiv.innerHTML = html;
                    resumenDiv.style.display = 'block';
                })
                .catch(() => {
                    resumenDiv.style.display = 'none';
                });
        } else {
            resumenDiv.style.display = 'none';
        }
    }

    // Validar alquiler familiar
    function validarFamiliar() {
        const cantidad = parseInt(cantidadInput.value) || 0;
        if (familiarCheck.checked && (cantidad < 3 || cantidad > 5)) {
            familiarCheck.checked = false;
            alert('El alquiler familiar requiere entre 3 y 5 bicicletas');
        }
    }

    tipoSelect.addEventListener('change', actualizarPrecio);
    cantidadInput.addEventListener('input', () => {
        validarFamiliar();
        actualizarPrecio();
    });
    familiarCheck.addEventListener('change', () => {
        validarFamiliar();
        actualizarPrecio();
    });
});
</script>
{% endblock %}
```

## templates/alquileres.html
```html
{% extends "base.html" %}

{% block title %}Alquileres Activos - Sistema de Alquiler{% endblock %}

{% block content %}
<div class="d-flex justify-content-between align-items-center mb-4">
    <h2><i class="fas fa-calendar-check me-2"></i>Alquileres Activos</h2>
    <a href="{{ url_for('nuevo_alquiler') }}" class="btn btn-success">
        <i class="fas fa-plus me-2"></i>Nuevo Alquiler
    </a>
</div>

<div class="card">
    <div class="card-header">
        <h5 class="mb-0">Lista de Alquileres en Curso</h5>
    </div>
    <div class="card-body">
        {% if alquileres %}
        <div class="table-responsive">
            <table class="table table-hover">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Cliente</th>
                        <th>Tipo</th>
                        <th>Cantidad</th>
                        <th>Precio</th>
                        <th>Fecha Inicio</th>
                        <th>Estado</th>
                        <th>Acciones</th>
                    </tr>
                </thead>
                <tbody>
                    {% for alquiler, cliente in alquileres %}
                    <tr>
                        <td><span class="badge bg-primary">{{ alquiler.id }}</span></td>
                        <td>
                            <strong>{{ cliente.nombre }} {{ cliente.apellidos }}</strong><br>
                            <small class="text-muted">{{ cliente.dni }}</small>
                        </td>
                        <td>
                            <span class="badge 
                                {% if alquiler.tipo_alquiler == 'hora' %}bg-info{% endif %}
                                {% if alquiler.tipo_alquiler == 'dia' %}bg-success{% endif %}
                                {% if alquiler.tipo_alquiler == 'semana' %}bg-warning{% endif %}">
                                {{ alquiler.tipo_alquiler.title() }}
                            </span>
                            {% if alquiler.es_familiar %}
                                <span class="badge bg-secondary">Familiar</span>
                            {% endif %}
                        </td>
                        <td>{{ alquiler.cantidad_bicis }} bicis</td>
                        <td>
                            {% if alquiler.descuento_aplicado > 0 %}
                                <del class="text-muted">{{ "%.2f"|format(alquiler.precio_unitario * alquiler.cantidad_bicis) }}€</del><br>
                                <strong class="text-success">{{ "%.2f"|format(alquiler.precio_total) }}€</strong>
                            {% else %}
                                <strong>{{ "%.2f"|format(alquiler.precio_total) }}€</strong>
                            {% endif %}
                        </td>
                        <td>{{ alquiler.fecha_inicio.strftime('%d/%m/%Y %H:%M') if alquiler.fecha_inicio else 'N/A' }}</td>
                        <td>
                            <span class="badge bg-success">{{ alquiler.estado.title() }}</span>
                        </td>
                        <td>
                            <form method="POST" action="{{ url_for('devolver_alquiler', alquiler_id=alquiler.id) }}" 
                                  style="display: inline;" onsubmit="return confirm('¿Confirmar devolución?')">
                                <button type="submit" class="btn btn-sm btn-danger">
                                    <i class="fas fa-undo"></i> Devolver
                                </button>
                            </form>
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% else %}
        <div class="text-center py-5">
            <i class="fas fa-calendar-times fa-3x text-muted mb-3"></i>
            <h5 class="text-muted">No hay alquileres activos</h5>
            <p class="text-muted">Todos los alquileres han sido devueltos</p>
        </div>
        {% endif %}
    </div>
</div>
{% endblock %}
```

## templates/inventario.html
```html
{% extends "base.html" %}

{% block title %}Inventario - Sistema de Alquiler{% endblock %}

{% block content %}
<h2><i class="fas fa-warehouse me-2"></i>Gestión de Inventario</h2>

<div class="row mb-4">
    <div class="col-md-4">
        <div class="card bg-success text-white">
            <div class="card-body text-center">
                <h3>{{ stock_disponible }}</h3>
                <p class="mb-0">Bicicletas Disponibles</p>
            </div>
        </div>
    </div>
    <div class="col-md-4">
        <div class="card bg-primary text-white">
            <div class="card-body text-center">
                <h3>{{ stock_total }}</h3>
                <p class="mb-0">Stock Total</p>
            </div>
        </div>
    </div>
    <div class="col-md-4">
        <div class="card bg-warning text-white">
            <div class="card-body text-center">
                <h3>{{ stock_total - stock_disponible }}</h3>
                <p class="mb-0">Bicicletas Alquiladas</p>
            </div>
        </div>
    </div>
</div>

<div class="card mb-4">
    <div class="card-header">
        <h5 class="mb-0"><i class="fas fa-cog me-2"></i>Actualizar Stock</h5>
    </div>
    <div class="card-body">
        <form method="POST" action="{{ url_for('actualizar_stock') }}">
            <div class="row align-items-end">
                <div class="col-md-8">
                    <label for="nuevo_stock" class="form-label">Nuevo Stock Total</label>
                    <input type="number" class="form-control" id="nuevo_stock" name="nuevo_stock" 
                           value="{{ stock_total }}" min="{{ stock_total - stock_disponible }}" required>
                    <div class="form-text">
                        Mínimo permitido: {{ stock_total - stock_disponible }} 
                        (no se puede reducir por debajo de las bicis alquiladas)
                    </div>
                </div>
                <div class="col-md-4">
                    <button type="submit" class="btn btn-primary w-100">
                        <i class="fas fa-save me-2"></i>Actualizar Stock
                    </button>
                </div>
            </div>
        </form>
    </div>
</div>

{% if alquileres_activos %}
<div class="card">
    <div class="card-header">
        <h5 class="mb-0"><i class="fas fa-list me-2"></i>Detalle de Alquileres Activos</h5>
    </div>
    <div class="card-body">
        <div class="table-responsive">
            <table class="table table-sm">
                <thead>
                    <tr>
                        <th>ID</th>
                        <th>Cliente</th>
                        <th>Tipo</th>
                        <th>Cantidad</th>
                        <th>Fecha</th>
                    </tr>
                </thead>
                <tbody>
                    {% for alquiler, cliente in alquileres_activos %}
                    <tr>
                        <td>{{ alquiler.id }}</td>
                        <td>{{ cliente.nombre }} {{ cliente.apellidos }}</td>
                        <td>{{ alquiler.tipo_alquiler.title() }}</td>
                        <td>{{ alquiler.cantidad_bicis }}</td>
                        <td>{{ alquiler.fecha_inicio.strftime('%d/%m/%Y') if alquiler.fecha_inicio else 'N/A' }}</td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endif %}
{% endblock %}
```

## templates/editar_cliente.html
```html
{% extends "base.html" %}

{% block title %}Editar Cliente - Sistema de Alquiler{% endblock %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-lg-8">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0"><i class="fas fa-user-edit me-2"></i>Editar Cliente</h5>
            </div>
            <div class="card-body">
                <form method="POST">
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="nombre" class="form-label">Nombre *</label>
                            <input type="text" class="form-control" id="nombre" name="nombre" 
                                   value="{{ cliente.nombre }}" required>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="apellidos" class="form-label">Apellidos *</label>
                            <input type="text" class="form-control" id="apellidos" name="apellidos" 
                                   value="{{ cliente.apellidos }}" required>
                        </div>
                    </div>
                    
                    <div class="row">
                        <div class="col-md-6 mb-3">
                            <label for="dni" class="form-label">DNI</label>
                            <input type="text" class="form-control" id="dni" name="dni" 
                                   value="{{ cliente.dni }}" readonly>
                            <div class="form-text">El DNI no se puede modificar</div>
                        </div>
                        <div class="col-md-6 mb-3">
                            <label for="telefono" class="form-label">Teléfono</label>
                            <input type="tel" class="form-control" id="telefono" name="telefono"
                                   value="{{ cliente.telefono or '' }}">
                        </div>
                    </div>
                    
                    <div class="mb-3">
                        <label for="email" class="form-label">Email</label>
                        <input type="email" class="form-control" id="email" name="email"
                               value="{{ cliente.email or '' }}">
                    </div>
                    
                    <div class="mb-3">
                        <label for="numero_tarjeta" class="form-label">Número de Tarjeta *</label>
                        <input type="text" class="form-control" id="numero_tarjeta" name="numero_tarjeta" 
                               value="{{ cliente.numero_tarjeta }}" required pattern="[0-9]{16}">
                    </div>
                    
                    <div class="d-flex justify-content-between">
                        <a href="{{ url_for('listar_clientes') }}" class="btn btn-secondary">
                            <i class="fas fa-arrow-left me-2"></i>Volver
                        </a>
                        <button type="submit" class="btn btn-primary">
                            <i class="fas fa-save me-2"></i>Guardar Cambios
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```