# SOLUCIÓN AL PROBLEMA DE CLIENTES

## 🚨 Problema Identificado
El error ocurre porque Flask no encuentra las plantillas HTML. Las plantillas necesitan estar en archivos físicos dentro de la carpeta `templates/`.

## 💡 Solución Paso a Paso

### 1. Crear la Estructura de Carpetas
```bash
mkdir bike_rental_system
cd bike_rental_system
mkdir templates
mkdir static
```

### 2. Crear los Archivos Base
Copiar cada archivo de código en su ubicación correspondiente:

**Archivos en la raíz:**
- `app.py` (aplicación Flask)
- `models.py` (clases y lógica)
- `bike_rental.sql` (esquema BD)
- `requirements.txt` (dependencias)
- `init_project.py` (inicializador)

**Archivos en `templates/`:**
- `base.html` (plantilla base)
- `index.html` (página principal)
- `clientes.html` (lista de clientes)
- `nuevo_cliente.html` (formulario nuevo cliente)
- `editar_cliente.html` (formulario editar cliente)
- `alquileres.html` (lista de alquileres)
- `nuevo_alquiler.html` (formulario nuevo alquiler)
- `inventario.html` (gestión de inventario)

### 3. Ejecutar Inicializador
```bash
# Primero instalar Flask
pip install Flask

# Ejecutar el inicializador
python init_project.py
```

### 4. Verificar Estructura
Tu proyecto debe quedar así:
```
bike_rental_system/
├── app.py
├── models.py
├── bike_rental.sql
├── requirements.txt
├── init_project.py
├── bike_rental.db (se crea automáticamente)
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── clientes.html
│   ├── nuevo_cliente.html
│   ├── editar_cliente.html
│   ├── alquileres.html
│   ├── nuevo_alquiler.html
│   └── inventario.html
└── static/
    ├── css/
    ├── js/
    └── images/
```

### 5. Ejecutar la Aplicación
```bash
python app.py
```

### 6. Probar la Funcionalidad
1. Abrir http://localhost:5000
2. Ir a "Clientes" 
3. Intentar crear un nuevo cliente
4. Verificar que ya no hay errores

## 🛠️ Archivo de Contenido de Templates

### templates/base.html
```html
[Copiar el contenido del artifact "base.html"]
```

### templates/clientes.html
```html
[Copiar el contenido del artifact "clientes.html"]
```

### templates/nuevo_cliente.html
```html
[Copiar el contenido del artifact "nuevo_cliente.html"]
```

### templates/editar_cliente.html
```html
[Copiar el contenido del artifact "editar_cliente.html"]
```

### templates/alquileres.html
```html
[Copiar el contenido del artifact "alquileres.html"]
```

### templates/nuevo_alquiler.html
```html
[Copiar el contenido del artifact "nuevo_alquiler.html"]
```

### templates/inventario.html
```html
[Copiar el contenido del artifact "inventario.html"]
```

### templates/index.html
```html
[Copiar el contenido del artifact "index.html"]
```

## ⚠️ Errores Comunes

### Error: "TemplateNotFound"
- **Causa**: Los archivos HTML no están en `templates/`
- **Solución**: Crear la carpeta `templates/` y copiar todos los archivos HTML

### Error: "No module named Flask"
- **Causa**: Flask no está instalado
- **Solución**: `pip install Flask`

### Error: "database is locked"
- **Causa**: Conexión a BD no cerrada correctamente
- **Solución**: Reiniciar la aplicación

### Error al crear cliente: "already exists"
- **Causa**: DNI duplicado
- **Solución**: Usar un DNI diferente

## 🎯 Puntos de Verificación

1. ✅ Carpeta `templates/` existe
2. ✅ Archivo `templates/base.html` existe
3. ✅ Archivo `templates/clientes.html` existe
4. ✅ Flask está instalado (`pip list | grep Flask`)
5. ✅ Base de datos `bike_rental.db` se crea
6. ✅ La app inicia sin errores en http://localhost:5000
7. ✅ Navegación a "Clientes" funciona
8. ✅ "Nuevo Cliente" muestra el formulario

## 🚀 Comandos de Instalación Rápida

```bash
# Clonar estructura
mkdir bike_rental_system && cd bike_rental_system
mkdir templates static

# Instalar dependencias
pip install Flask

# Copiar archivos (manualmente cada archivo en su carpeta)
# ...

# Inicializar
python init_project.py

# Ejecutar
python app.py
```

Una vez completados estos pasos, el módulo de clientes debería funcionar perfectamente sin errores.