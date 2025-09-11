"""
Modelos y clases para el sistema de alquiler de bicicletas
models.py
"""

import sqlite3
from datetime import datetime
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from decimal import Decimal

@dataclass
class Cliente:
    """Clase para representar un cliente"""
    nombre: str
    apellidos: str
    dni: str
    email: str
    telefono: str
    numero_tarjeta: str
    id: int = None
    fecha_registro: datetime = None
    activo: bool = True

@dataclass
class Alquiler:
    """Clase para representar un alquiler"""
    cliente_id: int
    tipo_alquiler: str  # 'hora', 'dia', 'semana'
    cantidad_bicis: int
    precio_unitario: float
    precio_total: float
    es_familiar: bool = False
    descuento_aplicado: float = 0.0
    id: int = None
    fecha_inicio: datetime = None
    fecha_fin: datetime = None
    estado: str = 'activo'

@dataclass
class Factura:
    """Clase para representar una factura"""
    alquiler_id: int
    numero_factura: str
    importe_total: float
    id: int = None
    fecha_emision: datetime = None

class DatabaseManager:
    """Gestor de base de datos"""
    
    def __init__(self, db_path: str = "bike_rental.db"):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Inicializa la base de datos con las tablas"""
        try:
            with open('bike_rental.sql', 'r', encoding='utf-8') as sql_file:
                sql_script = sql_file.read()
                
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.executescript(sql_script)
            conn.commit()
            conn.close()
        except FileNotFoundError:
            # Si no existe el archivo SQL, crear las tablas directamente
            self._create_tables_directly()
    
    def _create_tables_directly(self):
        """Crea las tablas directamente si no existe el archivo SQL"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Crear tablas (código del SQL anterior)
        cursor.executescript("""
        CREATE TABLE IF NOT EXISTS configuracion (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stock_total INTEGER NOT NULL DEFAULT 100,
            stock_disponible INTEGER NOT NULL DEFAULT 100,
            precio_hora DECIMAL(10,2) NOT NULL DEFAULT 5.00,
            precio_dia DECIMAL(10,2) NOT NULL DEFAULT 20.00,
            precio_semana DECIMAL(10,2) NOT NULL DEFAULT 60.00,
            descuento_familiar DECIMAL(5,2) NOT NULL DEFAULT 30.00,
            fecha_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre VARCHAR(100) NOT NULL,
            apellidos VARCHAR(100) NOT NULL,
            dni VARCHAR(20) UNIQUE NOT NULL,
            email VARCHAR(100),
            telefono VARCHAR(20),
            numero_tarjeta VARCHAR(20) NOT NULL,
            fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            activo BOOLEAN DEFAULT TRUE
        );
        
        CREATE TABLE IF NOT EXISTS alquileres (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            tipo_alquiler VARCHAR(20) NOT NULL,
            cantidad_bicis INTEGER NOT NULL,
            es_familiar BOOLEAN DEFAULT FALSE,
            precio_unitario DECIMAL(10,2) NOT NULL,
            precio_total DECIMAL(10,2) NOT NULL,
            descuento_aplicado DECIMAL(10,2) DEFAULT 0.00,
            fecha_inicio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            fecha_fin TIMESTAMP,
            estado VARCHAR(20) DEFAULT 'activo',
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        );
        
        CREATE TABLE IF NOT EXISTS facturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alquiler_id INTEGER NOT NULL,
            numero_factura VARCHAR(50) UNIQUE NOT NULL,
            fecha_emision TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            importe_total DECIMAL(10,2) NOT NULL,
            FOREIGN KEY (alquiler_id) REFERENCES alquileres(id)
        );
        
        INSERT OR IGNORE INTO configuracion (id, stock_total, stock_disponible) 
        VALUES (1, 100, 100);
        """)
        
        conn.commit()
        conn.close()
    
    def get_connection(self):
        """Obtiene una conexión a la base de datos"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

class BikeRentalSystem:
    """Sistema principal de alquiler de bicicletas"""
    
    def __init__(self, db_path: str = "bike_rental.db"):
        self.db_manager = DatabaseManager(db_path)
        self.precios = {
            'hora': 5.0,
            'dia': 20.0,
            'semana': 60.0
        }
        self.descuento_familiar = 30.0
    
    def _load_precios(self):
        """Carga los precios desde la base de datos"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT precio_hora, precio_dia, precio_semana, descuento_familiar FROM configuracion WHERE id = 1")
        row = cursor.fetchone()
        if row:
            self.precios['hora'] = float(row['precio_hora'])
            self.precios['dia'] = float(row['precio_dia'])
            self.precios['semana'] = float(row['precio_semana'])
            self.descuento_familiar = float(row['descuento_familiar'])
        conn.close()
    
    # MÉTODOS PARA CLIENTES
    def registrar_cliente(self, cliente: Cliente) -> int:
        """Registra un nuevo cliente"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO clientes (nombre, apellidos, dni, email, telefono, numero_tarjeta)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (cliente.nombre, cliente.apellidos, cliente.dni, cliente.email, 
                  cliente.telefono, cliente.numero_tarjeta))
            
            cliente_id = cursor.lastrowid
            conn.commit()
            return cliente_id
        except sqlite3.IntegrityError:
            raise ValueError(f"Ya existe un cliente con DNI: {cliente.dni}")
        finally:
            conn.close()
    
    def obtener_cliente(self, cliente_id: int) -> Optional[Cliente]:
        """Obtiene un cliente por ID"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM clientes WHERE id = ? AND activo = TRUE", (cliente_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Cliente(
                id=row['id'],
                nombre=row['nombre'],
                apellidos=row['apellidos'],
                dni=row['dni'],
                email=row['email'],
                telefono=row['telefono'],
                numero_tarjeta=row['numero_tarjeta'],
                fecha_registro=row['fecha_registro'],
                activo=bool(row['activo'])
            )
        return None
    
    def obtener_todos_clientes(self) -> List[Cliente]:
        """Obtiene todos los clientes activos"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM clientes WHERE activo = TRUE ORDER BY nombre, apellidos")
        rows = cursor.fetchall()
        conn.close()
        
        return [Cliente(
            id=row['id'],
            nombre=row['nombre'],
            apellidos=row['apellidos'],
            dni=row['dni'],
            email=row['email'],
            telefono=row['telefono'],
            numero_tarjeta=row['numero_tarjeta'],
            fecha_registro=row['fecha_registro'],
            activo=bool(row['activo'])
        ) for row in rows]
    
    def actualizar_cliente(self, cliente_id: int, datos: Dict) -> bool:
        """Actualiza los datos de un cliente"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        campos_permitidos = ['nombre', 'apellidos', 'email', 'telefono', 'numero_tarjeta']
        campos_update = []
        valores = []
        
        for campo in campos_permitidos:
            if campo in datos:
                campos_update.append(f"{campo} = ?")
                valores.append(datos[campo])
        
        if not campos_update:
            return False
        
        valores.append(cliente_id)
        query = f"UPDATE clientes SET {', '.join(campos_update)} WHERE id = ?"
        
        cursor.execute(query, valores)
        affected = cursor.rowcount
        conn.commit()
        conn.close()
        
        return affected > 0
    
    # MÉTODOS PARA INVENTARIO
    def obtener_stock_disponible(self) -> int:
        """Obtiene el stock disponible de bicicletas"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT stock_disponible FROM configuracion WHERE id = 1")
        row = cursor.fetchone()
        conn.close()
        return row['stock_disponible'] if row else 0
    
    def obtener_stock_total(self) -> int:
        """Obtiene el stock total de bicicletas"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT stock_total FROM configuracion WHERE id = 1")
        row = cursor.fetchone()
        conn.close()
        return row['stock_total'] if row else 0
    
    def actualizar_stock(self, nuevo_stock_total: int) -> bool:
        """Actualiza el stock total de bicicletas"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        # Obtener bicis actualmente alquiladas
        cursor.execute("SELECT COALESCE(SUM(cantidad_bicis), 0) as alquiladas FROM alquileres WHERE estado = 'activo'")
        bicis_alquiladas = cursor.fetchone()['alquiladas']
        
        nuevo_stock_disponible = nuevo_stock_total - bicis_alquiladas
        
        if nuevo_stock_disponible < 0:
            conn.close()
            return False  # No se puede reducir el stock por debajo de las bicis alquiladas
        
        cursor.execute("""
            UPDATE configuracion 
            SET stock_total = ?, stock_disponible = ?, fecha_actualizacion = CURRENT_TIMESTAMP 
            WHERE id = 1
        """, (nuevo_stock_total, nuevo_stock_disponible))
        
        conn.commit()
        conn.close()
        return True
    
    # MÉTODOS PARA ALQUILERES
    def calcular_precio_alquiler(self, tipo: str, cantidad: int, es_familiar: bool = False) -> Tuple[float, float]:
        """Calcula el precio de un alquiler"""
        self._load_precios()
        
        precio_unitario = self.precios.get(tipo, 0)
        precio_total = precio_unitario * cantidad
        descuento = 0.0
        
        if es_familiar and cantidad >= 3:
            descuento = precio_total * (self.descuento_familiar / 100)
            precio_total -= descuento
        
        return precio_total, descuento
    
    def crear_alquiler(self, cliente_id: int, tipo_alquiler: str, cantidad_bicis: int, es_familiar: bool = False) -> int:
        """Crea un nuevo alquiler"""
        # Validaciones
        if tipo_alquiler not in ['hora', 'dia', 'semana']:
            raise ValueError("Tipo de alquiler inválido")
        
        if cantidad_bicis <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        
        if es_familiar and cantidad_bicis < 3:
            raise ValueError("El alquiler familiar requiere mínimo 3 bicicletas")
        
        if es_familiar and cantidad_bicis > 5:
            raise ValueError("El alquiler familiar permite máximo 5 bicicletas")
        
        # Verificar stock disponible
        stock_disponible = self.obtener_stock_disponible()
        if cantidad_bicis > stock_disponible:
            raise ValueError(f"Stock insuficiente. Disponible: {stock_disponible}")
        
        # Calcular precios
        precio_total, descuento = self.calcular_precio_alquiler(tipo_alquiler, cantidad_bicis, es_familiar)
        precio_unitario = self.precios[tipo_alquiler]
        
        # Crear alquiler en BD
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO alquileres 
            (cliente_id, tipo_alquiler, cantidad_bicis, es_familiar, precio_unitario, precio_total, descuento_aplicado)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (cliente_id, tipo_alquiler, cantidad_bicis, es_familiar, precio_unitario, precio_total, descuento))
        
        alquiler_id = cursor.lastrowid
        
        # Actualizar stock disponible
        cursor.execute("""
            UPDATE configuracion 
            SET stock_disponible = stock_disponible - ?
            WHERE id = 1
        """, (cantidad_bicis,))
        
        conn.commit()
        conn.close()
        
        return alquiler_id
    
    def obtener_alquiler(self, alquiler_id: int) -> Optional[Alquiler]:
        """Obtiene un alquiler por ID"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM alquileres WHERE id = ?", (alquiler_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Alquiler(
                id=row['id'],
                cliente_id=row['cliente_id'],
                tipo_alquiler=row['tipo_alquiler'],
                cantidad_bicis=row['cantidad_bicis'],
                es_familiar=bool(row['es_familiar']),
                precio_unitario=float(row['precio_unitario']),
                precio_total=float(row['precio_total']),
                descuento_aplicado=float(row['descuento_aplicado']),
                fecha_inicio=row['fecha_inicio'],
                fecha_fin=row['fecha_fin'],
                estado=row['estado']
            )
        return None
    
    def devolver_bicicletas(self, alquiler_id: int) -> Optional[Factura]:
        """Devuelve las bicicletas y genera una factura"""
        alquiler = self.obtener_alquiler(alquiler_id)
        if not alquiler or alquiler.estado != 'activo':
            return None
        
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        # Actualizar alquiler
        cursor.execute("""
            UPDATE alquileres 
            SET estado = 'devuelto', fecha_fin = CURRENT_TIMESTAMP 
            WHERE id = ?
        """, (alquiler_id,))
        
        # Actualizar stock disponible
        cursor.execute("""
            UPDATE configuracion 
            SET stock_disponible = stock_disponible + ?
            WHERE id = 1
        """, (alquiler.cantidad_bicis,))
        
        # Generar número de factura
        numero_factura = f"FAC-{datetime.now().strftime('%Y%m%d')}-{alquiler_id:06d}"
        
        # Crear factura
        cursor.execute("""
            INSERT INTO facturas (alquiler_id, numero_factura, importe_total)
            VALUES (?, ?, ?)
        """, (alquiler_id, numero_factura, alquiler.precio_total))
        
        factura_id = cursor.lastrowid
        
        conn.commit()
        conn.close()
        
        return Factura(
            id=factura_id,
            alquiler_id=alquiler_id,
            numero_factura=numero_factura,
            importe_total=alquiler.precio_total,
            fecha_emision=datetime.now()
        )
    
    def obtener_alquileres_activos(self) -> List[Tuple[Alquiler, Cliente]]:
        """Obtiene todos los alquileres activos con información del cliente"""
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT a.*, c.nombre, c.apellidos, c.dni
            FROM alquileres a
            JOIN clientes c ON a.cliente_id = c.id
            WHERE a.estado = 'activo'
            ORDER BY a.fecha_inicio DESC
        """)
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            alquiler = Alquiler(
                id=row['id'],
                cliente_id=row['cliente_id'],
                tipo_alquiler=row['tipo_alquiler'],
                cantidad_bicis=row['cantidad_bicis'],
                es_familiar=bool(row['es_familiar']),
                precio_unitario=float(row['precio_unitario']),
                precio_total=float(row['precio_total']),
                descuento_aplicado=float(row['descuento_aplicado']),
                fecha_inicio=row['fecha_inicio'],
                fecha_fin=row['fecha_fin'],
                estado=row['estado']
            )
            
            cliente = Cliente(
                id=row['cliente_id'],
                nombre=row['nombre'],
                apellidos=row['apellidos'],
                dni=row['dni'],
                email='', telefono='', numero_tarjeta=''  # Solo datos básicos
            )
            
            result.append((alquiler, cliente))
        
        return result
