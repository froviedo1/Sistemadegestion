#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Sistema de Gestión para Negocio de Ropa - Versión Android
Adaptado para dispositivos móviles usando Kivy
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup
from kivy.uix.scrollview import ScrollView
from kivy.uix.recycleview import RecycleView
from kivy.clock import Clock
import sqlite3
import datetime
import os

# Importaciones de Android (solo funcionan en Android)
try:
    from android.storage import primary_external_storage_path
    from android.permissions import request_permissions, Permission
    ANDROID = True
    # Solicitar permisos de almacenamiento
    request_permissions([Permission.WRITE_EXTERNAL_STORAGE, Permission.READ_EXTERNAL_STORAGE])
except ImportError:
    ANDROID = False

class DatabaseManager:
    """Gestor de base de datos SQLite para Android"""
    
    def __init__(self):
        # Obtener ruta de almacenamiento en Android
        if ANDROID:
            try:
                storage_path = primary_external_storage_path()
                db_path = os.path.join(storage_path, 'Android', 'data', 'com.gestionropa.app', 'files')
                os.makedirs(db_path, exist_ok=True)
                self.db_file = os.path.join(db_path, 'gestion_ropa.db')
            except:
                # Fallback a directorio local
                self.db_file = 'gestion_ropa.db'
        else:
            # En desarrollo (no Android)
            self.db_file = 'gestion_ropa.db'
        
        self.conn = sqlite3.connect(self.db_file)
        self.cursor = self.conn.cursor()
        self.init_database()
    
    def init_database(self):
        """Inicializar todas las tablas"""
        # Tabla de productos
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_articulo TEXT UNIQUE NOT NULL,
                descripcion TEXT NOT NULL,
                categoria TEXT,
                talla TEXT,
                color TEXT,
                precio_compra REAL DEFAULT 0,
                precio_venta REAL NOT NULL,
                stock_actual INTEGER DEFAULT 0,
                stock_minimo INTEGER DEFAULT 1,
                proveedor TEXT,
                fecha_ingreso TEXT,
                activo BOOLEAN DEFAULT 1
            )
        ''')
        
        # Tabla de clientes
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_cliente TEXT UNIQUE NOT NULL,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                telefono TEXT,
                email TEXT,
                direccion TEXT,
                fecha_registro TEXT,
                saldo_pendiente REAL DEFAULT 0,
                activo BOOLEAN DEFAULT 1
            )
        ''')
        
        # Tabla de ventas
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero_venta TEXT UNIQUE NOT NULL,
                cliente_id INTEGER,
                fecha TEXT,
                subtotal REAL,
                descuento REAL DEFAULT 0,
                total REAL,
                pagado REAL DEFAULT 0,
                saldo_pendiente REAL DEFAULT 0,
                estado TEXT DEFAULT 'Pendiente',
                observaciones TEXT,
                FOREIGN KEY (cliente_id) REFERENCES clientes (id)
            )
        ''')
        
        # Tabla de detalles de venta
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS detalle_ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                venta_id INTEGER,
                producto_id INTEGER,
                cantidad INTEGER,
                precio_unitario REAL,
                subtotal REAL,
                FOREIGN KEY (venta_id) REFERENCES ventas (id),
                FOREIGN KEY (producto_id) REFERENCES productos (id)
            )
        ''')
        
        # Tabla de pagos
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS pagos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                venta_id INTEGER,
                cliente_id INTEGER,
                fecha TEXT,
                monto REAL,
                metodo TEXT,
                referencia TEXT,
                observaciones TEXT,
                FOREIGN KEY (venta_id) REFERENCES ventas (id),
                FOREIGN KEY (cliente_id) REFERENCES clientes (id)
            )
        ''')
        
        self.conn.commit()
    
    def close(self):
        """Cerrar conexión"""
        if self.conn:
            self.conn.close()

# Instancia global de base de datos
db = DatabaseManager()

class MenuPrincipalScreen(Screen):
    """Pantalla principal del menú"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()
    
    def build_ui(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Título
        titulo = Label(
            text='👗 SISTEMA DE GESTIÓN\nNEGOCIO DE ROPA',
            font_size='24sp',
            size_hint_y=None,
            height='60dp',
            halign='center'
        )
        titulo.bind(size=titulo.setter('text_size'))
        layout.add_widget(titulo)
        
        # Botones principales en grid
        grid = GridLayout(cols=2, spacing=10, size_hint_y=None)
        grid.bind(minimum_height=grid.setter('height'))
        
        botones = [
            ('📦 STOCK', 'stock', '#3498db'),
            ('👥 CLIENTES', 'clientes', '#e74c3c'),
            ('🛒 VENTAS', 'ventas', '#27ae60'),
            ('💰 PAGOS', 'pagos', '#f39c12'),
            ('📊 REPORTES', 'reportes', '#9b59b6'),
            ('💾 BACKUP', 'backup', '#34495e'),
        ]
        
        for texto, screen, color in botones:
            btn = Button(
                text=texto,
                font_size='18sp',
                size_hint_y=None,
                height='100dp',
                background_color=self.hex_to_rgba(color),
                on_press=lambda x, s=screen: self.cambiar_pantalla(s)
            )
            grid.add_widget(btn)
        
        scroll = ScrollView()
        scroll.add_widget(grid)
        layout.add_widget(scroll)
        
        # Resumen del día
        self.resumen_label = Label(
            text='',
            font_size='14sp',
            size_hint_y=None,
            height='100dp',
            halign='center',
            valign='middle'
        )
        self.resumen_label.bind(size=self.resumen_label.setter('text_size'))
        layout.add_widget(self.resumen_label)
        
        self.add_widget(layout)
        self.actualizar_resumen()
    
    def hex_to_rgba(self, hex_color):
        """Convertir color hex a rgba para Kivy"""
        hex_color = hex_color.lstrip('#')
        r = int(hex_color[0:2], 16) / 255.0
        g = int(hex_color[2:4], 16) / 255.0
        b = int(hex_color[4:6], 16) / 255.0
        return (r, g, b, 1)
    
    def cambiar_pantalla(self, screen_name):
        """Cambiar a otra pantalla"""
        self.manager.current = screen_name
    
    def actualizar_resumen(self):
        """Actualizar resumen del día"""
        hoy = datetime.date.today().strftime('%Y-%m-%d')
        
        # Ventas del día
        db.cursor.execute(
            'SELECT COUNT(*), COALESCE(SUM(total), 0) FROM ventas WHERE DATE(fecha) = ?',
            (hoy,)
        )
        ventas_hoy = db.cursor.fetchone()
        
        # Productos con stock bajo
        db.cursor.execute(
            'SELECT COUNT(*) FROM productos WHERE stock_actual <= stock_minimo AND activo = 1'
        )
        stock_bajo = db.cursor.fetchone()[0]
        
        resumen = f"""📅 {datetime.date.today().strftime('%d/%m/%Y')}
🛒 Ventas hoy: {ventas_hoy[0]} - ${ventas_hoy[1]:.2f}
⚠️ Stock bajo: {stock_bajo} productos"""
        
        self.resumen_label.text = resumen

class StockScreen(Screen):
    """Pantalla de gestión de stock"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()
    
    def build_ui(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        # Título y botón volver
        header = BoxLayout(orientation='horizontal', size_hint_y=None, height='50dp')
        btn_volver = Button(text='← Volver', size_hint_x=None, width='100dp',
                           on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        titulo = Label(text='📦 GESTIÓN DE STOCK', font_size='20sp', halign='center')
        titulo.bind(size=titulo.setter('text_size'))
        header.add_widget(btn_volver)
        header.add_widget(titulo)
        header.add_widget(Label())  # Espaciador
        layout.add_widget(header)
        
        # Botones de acción
        btn_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height='50dp', spacing=5)
        btn_nuevo = Button(text='➕ Nuevo', on_press=self.agregar_producto)
        btn_editar = Button(text='✏️ Editar', on_press=self.editar_producto)
        btn_eliminar = Button(text='🗑️ Eliminar', on_press=self.eliminar_producto)
        btn_layout.add_widget(btn_nuevo)
        btn_layout.add_widget(btn_editar)
        btn_layout.add_widget(btn_eliminar)
        layout.add_widget(btn_layout)
        
        # Búsqueda
        search_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height='40dp')
        self.search_input = TextInput(hint_text='🔍 Buscar producto...', multiline=False)
        self.search_input.bind(text=self.filtrar_productos)
        search_layout.add_widget(self.search_input)
        layout.add_widget(search_layout)
        
        # Lista de productos (ScrollView con RecycleView)
        scroll = ScrollView()
        self.productos_list = BoxLayout(orientation='vertical', spacing=5, size_hint_y=None)
        self.productos_list.bind(minimum_height=self.productos_list.setter('height'))
        scroll.add_widget(self.productos_list)
        layout.add_widget(scroll)
        
        self.add_widget(layout)
        self.cargar_productos()
    
    def cargar_productos(self, filtro=''):
        """Cargar productos desde la base de datos"""
        self.productos_list.clear_widgets()
        
        if filtro:
            db.cursor.execute('''
                SELECT numero_articulo, descripcion, categoria, talla, color,
                       precio_venta, stock_actual, stock_minimo
                FROM productos
                WHERE activo = 1 AND (
                    LOWER(numero_articulo) LIKE ? OR
                    LOWER(descripcion) LIKE ? OR
                    LOWER(categoria) LIKE ?
                )
                ORDER BY numero_articulo
            ''', (f'%{filtro}%', f'%{filtro}%', f'%{filtro}%'))
        else:
            db.cursor.execute('''
                SELECT numero_articulo, descripcion, categoria, talla, color,
                       precio_venta, stock_actual, stock_minimo
                FROM productos
                WHERE activo = 1
                ORDER BY numero_articulo
            ''')
        
        productos = db.cursor.fetchall()
        
        for producto in productos:
            num_art, desc, cat, talla, color, precio, stock, stock_min = producto
            
            # Crear card de producto
            card = Button(
                text=f"{num_art} - {desc}\n{cat} | {talla} | {color}\n${precio:.2f} | Stock: {stock}",
                size_hint_y=None,
                height='100dp',
                text_size=(None, None),
                halign='left',
                valign='middle',
                padding=(10, 10)
            )
            card.bind(on_press=lambda x, p=producto: self.seleccionar_producto(p))
            
            # Color según stock
            if stock <= stock_min:
                card.background_color = (1, 0.8, 0.8, 1)  # Rojo claro
            
            self.productos_list.add_widget(card)
    
    def filtrar_productos(self, instance, value):
        """Filtrar productos según búsqueda"""
        self.cargar_productos(value.lower())
    
    def seleccionar_producto(self, producto):
        """Producto seleccionado (para editar/eliminar)"""
        self.producto_seleccionado = producto
    
    def agregar_producto(self, instance):
        """Abrir formulario para agregar producto"""
        popup = AgregarProductoPopup(callback=self.cargar_productos)
        popup.open()
    
    def editar_producto(self, instance):
        """Editar producto seleccionado"""
        if not hasattr(self, 'producto_seleccionado'):
            self.mostrar_error('Selecciona un producto primero')
            return
        popup = EditarProductoPopup(self.producto_seleccionado, callback=self.cargar_productos)
        popup.open()
    
    def eliminar_producto(self, instance):
        """Eliminar producto seleccionado"""
        if not hasattr(self, 'producto_seleccionado'):
            self.mostrar_error('Selecciona un producto primero')
            return
        
        num_art = self.producto_seleccionado[0]
        popup = Popup(
            title='Confirmar',
            content=Label(text=f'¿Eliminar producto {num_art}?'),
            size_hint=(0.8, 0.3)
        )
        btn_confirmar = Button(text='Eliminar', on_press=lambda x: self.confirmar_eliminar(num_art, popup))
        popup.content = BoxLayout(orientation='vertical')
        popup.content.add_widget(Label(text=f'¿Eliminar producto {num_art}?'))
        popup.content.add_widget(btn_confirmar)
        popup.open()
    
    def confirmar_eliminar(self, num_art, popup):
        """Confirmar eliminación"""
        db.cursor.execute('UPDATE productos SET activo = 0 WHERE numero_articulo = ?', (num_art,))
        db.conn.commit()
        popup.dismiss()
        self.cargar_productos()
        self.mostrar_mensaje('Producto eliminado')
    
    def mostrar_error(self, mensaje):
        """Mostrar mensaje de error"""
        popup = Popup(title='Error', content=Label(text=mensaje), size_hint=(0.8, 0.3))
        popup.open()
    
    def mostrar_mensaje(self, mensaje):
        """Mostrar mensaje"""
        popup = Popup(title='Éxito', content=Label(text=mensaje), size_hint=(0.8, 0.3))
        popup.open()

class AgregarProductoPopup(Popup):
    """Popup para agregar nuevo producto"""
    
    def __init__(self, callback, **kwargs):
        super().__init__(**kwargs)
        self.title = '➕ Agregar Producto'
        self.size_hint = (0.9, 0.9)
        self.callback = callback
        self.build_ui()
    
    def build_ui(self):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        
        scroll = ScrollView()
        form = BoxLayout(orientation='vertical', spacing=10, size_hint_y=None)
        form.bind(minimum_height=form.setter('height'))
        
        # Generar número de artículo
        db.cursor.execute('SELECT COUNT(*) FROM productos')
        count = db.cursor.fetchone()[0]
        num_art = f"ART{count + 1:04d}"
        
        # Campos del formulario
        self.num_art_input = TextInput(text=num_art, hint_text='Número de Artículo', readonly=True)
        self.desc_input = TextInput(hint_text='Descripción *', multiline=False)
        self.cat_input = TextInput(hint_text='Categoría', multiline=False)
        self.talla_input = TextInput(hint_text='Talla', multiline=False)
        self.color_input = TextInput(hint_text='Color', multiline=False)
        self.precio_compra_input = TextInput(hint_text='Precio Compra', multiline=False)
        self.precio_venta_input = TextInput(hint_text='Precio Venta *', multiline=False)
        self.stock_input = TextInput(text='0', hint_text='Stock Inicial', multiline=False)
        self.stock_min_input = TextInput(text='1', hint_text='Stock Mínimo', multiline=False)
        self.proveedor_input = TextInput(hint_text='Proveedor', multiline=False)
        
        form.add_widget(Label(text='Número de Artículo:', size_hint_y=None, height='30dp'))
        form.add_widget(self.num_art_input)
        form.add_widget(Label(text='Descripción *:', size_hint_y=None, height='30dp'))
        form.add_widget(self.desc_input)
        form.add_widget(Label(text='Categoría:', size_hint_y=None, height='30dp'))
        form.add_widget(self.cat_input)
        form.add_widget(Label(text='Talla:', size_hint_y=None, height='30dp'))
        form.add_widget(self.talla_input)
        form.add_widget(Label(text='Color:', size_hint_y=None, height='30dp'))
        form.add_widget(self.color_input)
        form.add_widget(Label(text='Precio Compra:', size_hint_y=None, height='30dp'))
        form.add_widget(self.precio_compra_input)
        form.add_widget(Label(text='Precio Venta *:', size_hint_y=None, height='30dp'))
        form.add_widget(self.precio_venta_input)
        form.add_widget(Label(text='Stock Inicial:', size_hint_y=None, height='30dp'))
        form.add_widget(self.stock_input)
        form.add_widget(Label(text='Stock Mínimo:', size_hint_y=None, height='30dp'))
        form.add_widget(self.stock_min_input)
        form.add_widget(Label(text='Proveedor:', size_hint_y=None, height='30dp'))
        form.add_widget(self.proveedor_input)
        
        scroll.add_widget(form)
        layout.add_widget(scroll)
        
        # Botones
        btn_layout = BoxLayout(orientation='horizontal', size_hint_y=None, height='50dp', spacing=10)
        btn_guardar = Button(text='💾 Guardar', on_press=self.guardar)
        btn_cancelar = Button(text='❌ Cancelar', on_press=self.dismiss)
        btn_layout.add_widget(btn_guardar)
        btn_layout.add_widget(btn_cancelar)
        layout.add_widget(btn_layout)
        
        self.content = layout
    
    def guardar(self, instance):
        """Guardar producto"""
        try:
            # Validar campos obligatorios
            if not self.desc_input.text.strip():
                self.mostrar_error('La descripción es obligatoria')
                return
            
            if not self.precio_venta_input.text.strip():
                self.mostrar_error('El precio de venta es obligatorio')
                return
            
            precio_venta = float(self.precio_venta_input.text)
            if precio_venta <= 0:
                self.mostrar_error('El precio de venta debe ser mayor a 0')
                return
            
            fecha_actual = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            db.cursor.execute('''
                INSERT INTO productos (numero_articulo, descripcion, categoria, talla, color,
                                     precio_compra, precio_venta, stock_actual, stock_minimo,
                                     proveedor, fecha_ingreso)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                self.num_art_input.text,
                self.desc_input.text.strip(),
                self.cat_input.text.strip(),
                self.talla_input.text.strip(),
                self.color_input.text.strip(),
                float(self.precio_compra_input.text or 0),
                precio_venta,
                int(self.stock_input.text or 0),
                int(self.stock_min_input.text or 1),
                self.proveedor_input.text.strip(),
                fecha_actual
            ))
            
            db.conn.commit()
            self.dismiss()
            if self.callback:
                self.callback()
            self.mostrar_mensaje('Producto agregado correctamente')
            
        except ValueError:
            self.mostrar_error('Verifica los valores numéricos')
        except sqlite3.IntegrityError:
            self.mostrar_error('El número de artículo ya existe')
        except Exception as e:
            self.mostrar_error(f'Error: {str(e)}')
    
    def mostrar_error(self, mensaje):
        """Mostrar error"""
        popup = Popup(title='Error', content=Label(text=mensaje), size_hint=(0.8, 0.3))
        popup.open()
    
    def mostrar_mensaje(self, mensaje):
        """Mostrar mensaje"""
        popup = Popup(title='Éxito', content=Label(text=mensaje), size_hint=(0.8, 0.3))
        popup.open()

class EditarProductoPopup(Popup):
    """Popup para editar producto"""
    
    def __init__(self, producto, callback, **kwargs):
        super().__init__(**kwargs)
        self.title = '✏️ Editar Producto'
        self.size_hint = (0.9, 0.9)
        self.producto = producto
        self.callback = callback
        self.build_ui()
    
    def build_ui(self):
        # Similar a AgregarProductoPopup pero con datos precargados
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        layout.add_widget(Label(text='Función de editar en desarrollo'))
        btn_cerrar = Button(text='Cerrar', on_press=self.dismiss)
        layout.add_widget(btn_cerrar)
        self.content = layout

# Pantallas placeholder para otros módulos
class ClientesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10)
        layout.add_widget(Label(text='👥 GESTIÓN DE CLIENTES\n(En desarrollo)'))
        btn_volver = Button(text='← Volver', on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        layout.add_widget(btn_volver)
        self.add_widget(layout)

class VentasScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10)
        layout.add_widget(Label(text='🛒 REALIZAR VENTAS\n(En desarrollo)'))
        btn_volver = Button(text='← Volver', on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        layout.add_widget(btn_volver)
        self.add_widget(layout)

class PagosScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10)
        layout.add_widget(Label(text='💰 GESTIÓN DE PAGOS\n(En desarrollo)'))
        btn_volver = Button(text='← Volver', on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        layout.add_widget(btn_volver)
        self.add_widget(layout)

class ReportesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10)
        layout.add_widget(Label(text='📊 REPORTES Y ANÁLISIS\n(En desarrollo)'))
        btn_volver = Button(text='← Volver', on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        layout.add_widget(btn_volver)
        self.add_widget(layout)

class BackupScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=10)
        layout.add_widget(Label(text='💾 RESPALDO Y BACKUP\n(En desarrollo)'))
        btn_volver = Button(text='← Volver', on_press=lambda x: setattr(self.manager, 'current', 'menu'))
        layout.add_widget(btn_volver)
        self.add_widget(layout)

class GestionRopaApp(App):
    """Aplicación principal"""
    
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MenuPrincipalScreen(name='menu'))
        sm.add_widget(StockScreen(name='stock'))
        sm.add_widget(ClientesScreen(name='clientes'))
        sm.add_widget(VentasScreen(name='ventas'))
        sm.add_widget(PagosScreen(name='pagos'))
        sm.add_widget(ReportesScreen(name='reportes'))
        sm.add_widget(BackupScreen(name='backup'))
        return sm
    
    def on_stop(self):
        """Cerrar base de datos al salir"""
        db.close()

if __name__ == '__main__':
    GestionRopaApp().run()

