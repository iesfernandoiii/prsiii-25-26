# Sistema de Alquiler de Bicicletas - Guía de Instalación

## Estructura del Proyecto

```
bike_rental_system/
├── app.py                  # Aplicación Flask principal
├── models.py              # Modelos y lógica de negocio
├── bike_rental.sql        # Script de base de datos
├── requirements.txt       # Dependencias de Python
├── README.md             # Documentación
├── templates/            # Plantillas HTML
│   ├── base.html
│   ├── index.html
│   ├── clientes.html
│   ├── nuevo_cliente.html
│   ├── editar_cliente.html
│   ├── alquileres.html
│   ├── nuevo_alquiler.html
│   └── inventario.html
├── static/              # Archivos estáticos (CSS, JS, imágenes)
│   ├── css/
│   ├── js/
│   └── images/
└── bike_rental.db       # Base de datos SQLite (se crea automáticamente)
```

## Infraestructura Necesaria

### Requisitos del Sistema
- **Python 3.8 o superior**
- **Sistema Operativo**: Windows, macOS, o Linux
- **Navegador Web**: Chrome, Firefox, Safari, Edge (versiones recientes)

### Dependencias
- Flask 2.3.3 (framework web)
- SQLite (incluido con Python)
- Bootstrap 5.1.3 (vía CDN)
- Font Awesome 6.0.0 (vía CDN)

## Instalación Paso a Paso

### 1. Crear el Entorno de Proyecto

```bash
# Crear directorio del proyecto
mkdir bike_rental_system
cd bike_rental_system

# Crear entorno virtual (recomendado)
python -m venv venv

# Activar entorno virtual
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate
```

### 2. Instalar Dependencias

```bash
# Instalar Flask y dependencias
pip install -r requirements.txt

# O instalar manualmente:
pip install Flask==2.3.3
```

### 3. Crear la Estructura de Directorios

```bash
# Crear directorios necesarios
mkdir templates
mkdir static
mkdir static/css
mkdir static/js
mkdir static/images
```

### 4. Copiar los Archivos del Proyecto

Crear los siguientes archivos con el contenido proporcionado:

1. **app.py** - Aplicación Flask principal
2. **models.py** - Modelos y lógica de negocio
3. **bike_rental.sql** - Script de base de datos
4. **requirements.txt** - Dependencias
5. **templates/*.html** - Todas las plantillas HTML

### 5. Inicializar la Base de Datos

```bash
# La base de datos se crea automáticamente al ejecutar la aplicación
# O puedes crearla manualmente:
python -c "from models import BikeRentalSystem; BikeRentalSystem()"
```

### 6. Ejecutar la Aplicación

```bash
# Ejecutar el servidor de desarrollo
python app.py

# La aplicación estará disponible en:
# http://localhost:5000
```

## Configuración para Producción

### 1. Variables de Entorno

```bash
# Crear archivo .env (opcional)
FLASK_ENV=production
SECRET_KEY=tu-clave-secreta-muy-segura-aqui
DATABASE_PATH=/ruta/completa/a/bike_rental.db
```

### 2. Servidor Web (Gunicorn)

```bash
# Instalar Gunicorn
pip install gunicorn

# Ejecutar con Gunicorn
gunicorn --bind 0.0.0.0:5000 app:app
```

### 3. Nginx (Proxy Reverso)

```nginx
server {
    listen 80;
    server_name tu-dominio.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /static {
        alias /ruta/a/tu/proyecto/static;
    }
}
```

## Uso de la Aplicación

### Funcionalidades Principales

1. **Gestión de Clientes**:
   - Registrar nuevos clientes con datos personales
   - Editar información de clientes existentes
   - Visualizar lista completa de clientes

2. **Control de Inventario**:
   - Ver stock disponible y total de bicicletas
   - Actualizar cantidad total de bicicletas
   - Monitor de bicicletas alquiladas vs disponibles

3. **Sistema de Alquileres**:
   - Crear alquileres por hora, día o semana
   - Aplicar descuentos familiares (30% para 3-5 bicis)
   - Gestionar devoluciones con facturación automática
   - Validación de stock disponible

4. **Facturación**:
   - Generación automática de facturas en devoluciones
   - Cálculo de precios con descuentos aplicados
   - Numeración secuencial de facturas

### Tarifas por Defecto
- **Por Hora**: 5€
- **Por Día**: 20€
- **Por Semana**: 60€
- **Descuento Familiar**: 30% (3-5 bicicletas)

### API Endpoints
- `GET /api/stock` - Consultar stock disponible
- `GET /api/calcular-precio` - Calcular precio de alquiler

## Características Técnicas

### Seguridad
- Validación de formularios en frontend y backend
- Prevención de inyección SQL con consultas parametrizadas
- Gestión segura de sesiones con Flask

### Performance
- Base de datos SQLite optimizada para aplicaciones pequeñas-medianas
- Consultas eficientes con índices en campos clave
- Interfaz responsiva con carga rápida

### Escalabilidad
- Arquitectura modular fácil de extender
- Separación clara entre modelos, vistas y controladores
- API REST preparada para integraciones futuras

## Solución de Problemas

### Error: "No module named 'Flask'"
```bash
pip install Flask
```

### Error: "Database locked"
```bash
# Cerrar todas las conexiones a la BD
# Reiniciar la aplicación
```

### Error: "Port 5000 is already in use"
```bash
# Cambiar el puerto en app.py:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Base de Datos No Se Crea
```bash
# Verificar permisos de escritura en el directorio
# Crear manualmente:
python -c "from models import DatabaseManager; DatabaseManager()"
```

## Mantenimiento

### Backup de Base de Datos
```bash
# Copiar archivo SQLite
cp bike_rental.db bike_rental_backup_$(date +%Y%m%d).db
```

### Logs de Aplicación
```python
# Agregar logging en app.py
import logging
logging.basicConfig(level=logging.INFO)
```

### Monitoreo
- Verificar espacio en disco para la base de datos
- Monitorear uso de memoria de la aplicación
- Revisar logs de errores regularmente

## Extensiones Futuras

1. **Autenticación de Usuarios**: Sistema de login para empleados
2. **Reservas Online**: Portal web para clientes
3. **Pagos Online**: Integración con pasarelas de pago
4. **Notificaciones**: Email/SMS para recordatorios
5. **Reportes**: Dashboard con estadísticas de uso
6. **Mantenimiento**: Seguimiento del estado de las bicicletas
7. **Geolocalización**: Múltiples ubicaciones de tiendas

La aplicación está diseñada para ser fácilmente extendible y mantenible, con una base sólida para futuras mejoras.