# 📱 Sistema de Gestión de Ropa - Versión Android

## 📋 Descripción

Esta es la versión adaptada del sistema de gestión de negocio de ropa para dispositivos Android. Utiliza **Kivy** como framework de interfaz y **SQLite** para el almacenamiento de datos.

## ✨ Características

- ✅ **Gestión de Stock/Inventario** - Completa y funcional
- 🔄 **Gestión de Clientes** - En desarrollo
- 🔄 **Sistema de Ventas** - En desarrollo
- 🔄 **Control de Pagos** - En desarrollo
- 🔄 **Reportes y Análisis** - En desarrollo
- 🔄 **Respaldos** - En desarrollo

## 🛠️ Requisitos para Compilar

### En Windows (usando WSL o Linux):

1. **Python 3.8+**
2. **Buildozer** - Herramienta para compilar APK
3. **Android SDK y NDK**
4. **Java JDK**

### Instalación de Buildozer:

```bash
pip install buildozer
```

### Instalación de dependencias del sistema (Linux/WSL):

```bash
sudo apt-get update
sudo apt-get install -y git zip unzip openjdk-11-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
```

## 📦 Compilación del APK

1. **Navegar al directorio del proyecto:**
   ```bash
   cd android_app
   ```

2. **Inicializar buildozer (solo la primera vez):**
   ```bash
   buildozer init
   ```

3. **Compilar el APK:**
   ```bash
   buildozer android debug
   ```
   
   Para una versión de release (firmada):
   ```bash
   buildozer android release
   ```

4. **El APK se generará en:**
   ```
   android_app/bin/gestionropa-1.0-arm64-v8a-debug.apk
   ```

## 🚀 Instalación en Dispositivo Android

1. **Habilitar fuentes desconocidas:**
   - Configuración → Seguridad → Permitir instalación de apps de fuentes desconocidas

2. **Transferir el APK al dispositivo:**
   - Por USB, email, o almacenamiento en la nube

3. **Instalar:**
   - Abrir el archivo APK en el dispositivo
   - Seguir las instrucciones de instalación

## 📱 Uso de la Aplicación

### Primera Ejecución:

1. La aplicación solicitará permisos de almacenamiento
2. Se creará automáticamente la base de datos en:
   ```
   /storage/emulated/0/Android/data/com.gestionropa.app/files/gestion_ropa.db
   ```

### Funcionalidades Disponibles:

#### 📦 Gestión de Stock:
- **Agregar Producto:** Toca el botón "➕ Nuevo"
- **Buscar Producto:** Usa el campo de búsqueda
- **Editar Producto:** Selecciona un producto y toca "✏️ Editar"
- **Eliminar Producto:** Selecciona un producto y toca "🗑️ Eliminar"

#### 👥 Gestión de Clientes:
- (En desarrollo)

#### 🛒 Realizar Ventas:
- (En desarrollo)

## 🔧 Solución de Problemas

### Error: "buildozer: command not found"
```bash
pip install --upgrade buildozer
```

### Error al compilar: "NDK not found"
- Descargar Android NDK desde: https://developer.android.com/ndk/downloads
- Configurar la ruta en `buildozer.spec`:
  ```
  android.ndk = /ruta/al/ndk
  ```

### Error: Permisos de almacenamiento
- La app solicita permisos automáticamente
- Si no aparecen, ir a: Configuración → Apps → Sistema Gestión Ropa → Permisos → Almacenamiento

## 📊 Estructura del Proyecto

```
android_app/
├── main.py              # Código principal de la aplicación
├── buildozer.spec       # Configuración de compilación
├── requirements.txt     # Dependencias Python
└── README_ANDROID.md    # Este archivo
```

## 🔄 Sincronización de Datos

**Nota:** Actualmente la aplicación funciona de forma local en cada dispositivo. Los datos no se sincronizan entre dispositivos.

Para sincronizar datos entre dispositivos:
1. Exportar base de datos desde un dispositivo
2. Copiar el archivo `.db` al otro dispositivo
3. Reemplazar la base de datos en el nuevo dispositivo

## 📝 Notas de Desarrollo

- La aplicación usa **Kivy** para la interfaz, que es multiplataforma
- La base de datos es **SQLite**, compatible con Android
- Los permisos de almacenamiento son necesarios para guardar la base de datos
- La app está optimizada para pantallas táctiles y orientación vertical

## 🆘 Soporte

Para problemas o preguntas:
1. Revisar la documentación del sistema original
2. Verificar los logs de la aplicación
3. Consultar la documentación de Kivy: https://kivy.org/doc/stable/

## 📄 Licencia

Mismo que el sistema original.

---

**Versión Android 1.0** - Basado en Sistema de Gestión v2.0

