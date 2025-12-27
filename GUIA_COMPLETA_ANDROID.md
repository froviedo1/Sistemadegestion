# 📱 Guía Completa - Sistema de Gestión de Ropa para Android

## 📋 Índice

1. [Introducción](#introducción)
2. [Características](#características)
3. [Requisitos del Sistema](#requisitos-del-sistema)
4. [Instalación](#instalación)
5. [Uso de la Aplicación](#uso-de-la-aplicación)
6. [Estructura del Proyecto](#estructura-del-proyecto)
7. [Desarrollo y Personalización](#desarrollo-y-personalización)
8. [Solución de Problemas](#solución-de-problemas)
9. [Preguntas Frecuentes](#preguntas-frecuentes)

---

## Introducción

Esta es la versión Android del **Sistema de Gestión para Negocio de Ropa**, adaptada específicamente para dispositivos móviles Android. La aplicación permite gestionar inventario, clientes, ventas y pagos directamente desde tu teléfono o tablet Android.

### Tecnologías Utilizadas

- **Kivy**: Framework Python para aplicaciones móviles multiplataforma
- **SQLite**: Base de datos local (no requiere internet)
- **Python 3.8+**: Lenguaje de programación
- **Buildozer**: Herramienta para compilar APK

---

## Características

### ✅ Implementado

- **📦 Gestión de Stock Completa**
  - Agregar productos con número de artículo automático
  - Editar productos existentes
  - Eliminar productos (marcar como inactivo)
  - Búsqueda en tiempo real
  - Alertas de stock bajo
  - Visualización de productos con información completa

### 🔄 En Desarrollo

- **👥 Gestión de Clientes**
  - Registro de clientes
  - Historial de compras
  - Saldos pendientes

- **🛒 Sistema de Ventas**
  - Proceso de venta completo
  - Descuento automático de stock
  - Múltiples métodos de pago
  - Comprobantes de venta

- **💰 Control de Pagos**
  - Registro de pagos
  - Seguimiento de saldos
  - Historial de transacciones

- **📊 Reportes y Análisis**
  - Ventas por período
  - Productos más vendidos
  - Análisis de inventario
  - Exportación de datos

- **💾 Respaldos**
  - Backup automático
  - Exportar/Importar base de datos
  - Restaurar desde backup

---

## Requisitos del Sistema

### Para el Dispositivo Android:

- **Android 5.0 (API 21)** o superior
- **50 MB** de espacio libre
- **Permisos de almacenamiento** (para guardar la base de datos)

### Para Compilar el APK:

- **Linux** (Ubuntu/Debian recomendado) o **Windows con WSL2**
- **Python 3.8+**
- **Buildozer**
- **Android SDK y NDK** (se descargan automáticamente)

---

## Instalación

### Opción A: Instalar APK Pre-compilado

1. Descargar el archivo `.apk`
2. Habilitar "Fuentes desconocidas" en tu dispositivo
3. Abrir el archivo APK e instalar
4. Abrir la aplicación y aceptar permisos

### Opción B: Compilar desde Código

Ver [INSTALACION_RAPIDA.md](INSTALACION_RAPIDA.md) para instrucciones detalladas.

---

## Uso de la Aplicación

### Primera Ejecución

1. Al abrir la app por primera vez, se solicitarán permisos de almacenamiento
2. **Aceptar** los permisos (necesarios para guardar la base de datos)
3. La base de datos se creará automáticamente

### Menú Principal

La pantalla principal muestra:

- **📦 GESTIÓN STOCK**: Administrar inventario
- **👥 GESTIÓN CLIENTES**: Administrar clientes
- **🛒 REALIZAR VENTAS**: Procesar ventas
- **💰 GESTIÓN PAGOS**: Controlar pagos
- **📊 REPORTES Y ANÁLISIS**: Ver estadísticas
- **💾 RESPALDO Y BACKUP**: Hacer respaldos

### Gestión de Stock

#### Agregar Producto:

1. Tocar **📦 GESTIÓN STOCK**
2. Tocar **➕ Nuevo**
3. Completar el formulario:
   - **Número de Artículo**: Se genera automáticamente
   - **Descripción***: Obligatorio
   - **Categoría**: Opcional
   - **Talla**: Opcional
   - **Color**: Opcional
   - **Precio Compra**: Opcional
   - **Precio Venta***: Obligatorio
   - **Stock Inicial**: Por defecto 0
   - **Stock Mínimo**: Por defecto 1
   - **Proveedor**: Opcional
4. Tocar **💾 Guardar**

#### Buscar Producto:

1. En la pantalla de Stock, usar el campo de búsqueda
2. Escribir cualquier parte del nombre, código o categoría
3. Los resultados se filtran en tiempo real

#### Editar Producto:

1. Seleccionar un producto de la lista (tocar en él)
2. Tocar **✏️ Editar**
3. Modificar los campos necesarios
4. Guardar cambios

#### Eliminar Producto:

1. Seleccionar un producto
2. Tocar **🗑️ Eliminar**
3. Confirmar la eliminación
4. El producto se marcará como inactivo (no se borra físicamente)

### Indicadores Visuales

- **Fondo rojo claro**: Producto con stock bajo o agotado
- **Fondo blanco**: Stock normal

---

## Estructura del Proyecto

```
android_app/
├── main.py                  # Código principal de la aplicación
├── buildozer.spec           # Configuración de compilación
├── requirements.txt         # Dependencias Python
├── README_ANDROID.md        # Documentación principal
├── INSTALACION_RAPIDA.md    # Guía de instalación
└── GUIA_COMPLETA_ANDROID.md # Esta guía
```

### Archivos Generados:

- `gestion_ropa.db`: Base de datos SQLite (se crea automáticamente)
- `bin/*.apk`: Archivos APK compilados

---

## Desarrollo y Personalización

### Modificar la Aplicación

1. **Editar código:**
   - Abrir `main.py`
   - Realizar cambios
   - Guardar

2. **Probar cambios:**
   ```bash
   python3 main.py  # Ejecutar en PC para probar
   ```

3. **Recompilar APK:**
   ```bash
   buildozer android debug
   ```

### Agregar Nuevas Funcionalidades

#### Ejemplo: Agregar una nueva pantalla

```python
class NuevaPantallaScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical')
        layout.add_widget(Label(text='Nueva Pantalla'))
        self.add_widget(layout)

# En GestionRopaApp.build():
sm.add_widget(NuevaPantallaScreen(name='nueva'))
```

### Personalizar Colores

Los colores están definidos en el método `hex_to_rgba()`:

```python
def hex_to_rgba(self, hex_color):
    # Convertir #3498db a (0.2, 0.6, 0.86, 1)
```

### Modificar Base de Datos

Las tablas se crean en `DatabaseManager.init_database()`. Para agregar nuevas tablas:

```python
self.cursor.execute('''
    CREATE TABLE IF NOT EXISTS nueva_tabla (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        campo1 TEXT,
        campo2 INTEGER
    )
''')
```

---

## Solución de Problemas

### La app se cierra al abrir

**Causa:** Permisos de almacenamiento no otorgados

**Solución:**
1. Configuración → Apps → Sistema Gestión Ropa
2. Permisos → Almacenamiento → Permitir
3. Reiniciar la aplicación

### No se guardan los productos

**Causa:** Permisos de escritura no otorgados

**Solución:**
- Verificar permisos de almacenamiento
- Verificar que haya espacio disponible

### La búsqueda no funciona

**Causa:** Error en la base de datos

**Solución:**
- Cerrar y reabrir la aplicación
- Si persiste, eliminar y reinstalar

### El APK no se instala

**Causa:** Fuentes desconocidas deshabilitadas

**Solución:**
1. Configuración → Seguridad
2. Habilitar "Fuentes desconocidas"
3. Intentar instalar nuevamente

### Error al compilar APK

**Causa:** Dependencias faltantes

**Solución:**
```bash
# Instalar todas las dependencias
sudo apt-get update
sudo apt-get install -y git zip unzip openjdk-11-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
pip3 install buildozer
```

---

## Preguntas Frecuentes

### ¿Necesito internet para usar la app?

**No.** La aplicación funciona completamente offline. La base de datos se guarda localmente en el dispositivo.

### ¿Puedo usar la app en múltiples dispositivos?

**Sí**, pero los datos no se sincronizan automáticamente. Debes exportar/importar la base de datos manualmente.

### ¿Cómo hago un respaldo?

La función de respaldo está en desarrollo. Por ahora, puedes copiar manualmente el archivo `gestion_ropa.db` desde:
```
/storage/emulated/0/Android/data/com.gestionropa.app/files/
```

### ¿Puedo exportar datos a Excel?

Esta funcionalidad está planificada para futuras versiones.

### ¿La app consume mucha batería?

**No.** La app solo usa recursos cuando está activa. No hay procesos en segundo plano.

### ¿Qué versión de Android necesito?

**Android 5.0 (Lollipop)** o superior. Esto cubre más del 95% de los dispositivos Android actuales.

### ¿Puedo personalizar la app?

**Sí.** El código está disponible y puedes modificarlo según tus necesidades. Ver sección [Desarrollo y Personalización](#desarrollo-y-personalización).

---

## 📞 Soporte y Contacto

Para reportar problemas o sugerencias:
1. Revisar esta documentación
2. Verificar los logs de la aplicación
3. Consultar la documentación del sistema original

---

## 📄 Licencia

Mismo que el sistema original de escritorio.

---

**Versión Android 1.0** - Basado en Sistema de Gestión v2.0

**Última actualización:** Diciembre 2024

