# 🚀 Guía de Instalación Rápida - Android

## Opción 1: Compilar APK desde Código (Recomendado para desarrollo)

### Requisitos Previos:

1. **Sistema Operativo:**
   - Linux (Ubuntu/Debian recomendado)
   - O Windows con WSL2 (Windows Subsystem for Linux)

2. **Instalar Python 3.8+**
   ```bash
   python3 --version
   ```

3. **Instalar Buildozer:**
   ```bash
   pip3 install buildozer
   ```

4. **Instalar dependencias del sistema (Linux):**
   ```bash
   sudo apt-get update
   sudo apt-get install -y git zip unzip openjdk-11-jdk python3-pip autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
   ```

### Pasos de Compilación:

1. **Navegar al directorio:**
   ```bash
   cd android_app
   ```

2. **Compilar APK:**
   ```bash
   buildozer android debug
   ```

3. **Encontrar el APK generado:**
   ```
   bin/gestionropa-1.0-arm64-v8a-debug.apk
   ```

---

## Opción 2: Usar Servicio de Compilación Online (Más fácil)

### Usar Python-for-Android Online Builder:

1. **Subir el código a GitHub**
2. **Usar un servicio como:**
   - **GitHub Actions** (gratis)
   - **Bitrise** (gratis para proyectos open source)
   - **AppVeyor** (gratis)

### Configurar GitHub Actions:

Crear archivo `.github/workflows/build.yml`:

```yaml
name: Build Android APK

on:
  push:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Setup Python
      uses: actions/setup-python@v2
      with:
        python-version: '3.9'
    - name: Install dependencies
      run: |
        sudo apt-get update
        sudo apt-get install -y git zip unzip openjdk-11-jdk python3-pip
        pip install buildozer
    - name: Build APK
      run: |
        cd android_app
        buildozer android debug
    - name: Upload APK
      uses: actions/upload-artifact@v2
      with:
        name: app-debug
        path: android_app/bin/*.apk
```

---

## Opción 3: Compilar en Windows con Docker

1. **Instalar Docker Desktop**

2. **Usar contenedor de Buildozer:**
   ```bash
   docker run -it -v %cd%:/app kivy/buildozer buildozer android debug
   ```

---

## 📱 Instalación en Dispositivo Android

1. **Habilitar "Fuentes desconocidas":**
   - Configuración → Seguridad → Permitir instalación de apps de fuentes desconocidas
   - O en Android 8+: Configuración → Apps → Menú → Acceso especial → Instalar apps desconocidas

2. **Transferir APK al dispositivo:**
   - Por USB (modo transferencia de archivos)
   - Por email
   - Por Google Drive/Dropbox
   - Por Bluetooth

3. **Instalar:**
   - Abrir el archivo APK desde el administrador de archivos
   - Tocar "Instalar"
   - Aceptar permisos si se solicitan

---

## ✅ Verificar Instalación

1. Abrir la aplicación "Sistema Gestión Ropa"
2. La app solicitará permisos de almacenamiento (aceptar)
3. Deberías ver el menú principal con los botones:
   - 📦 STOCK
   - 👥 CLIENTES
   - 🛒 VENTAS
   - etc.

---

## 🔧 Solución de Problemas Comunes

### Error: "buildozer: command not found"
```bash
pip3 install --user buildozer
export PATH=$PATH:~/.local/bin
```

### Error: "NDK not found"
- Buildozer descargará el NDK automáticamente
- Si falla, descargar manualmente desde: https://developer.android.com/ndk/downloads
- Configurar en `buildozer.spec`: `android.ndk = /ruta/al/ndk`

### Error: "SDK not found"
- Buildozer descargará el SDK automáticamente
- Si falla, instalar Android Studio y configurar SDK

### APK no se instala en el dispositivo
- Verificar que "Fuentes desconocidas" esté habilitado
- Verificar que el APK sea compatible con la arquitectura del dispositivo (arm64-v8a, armeabi-v7a, x86)

### La app se cierra al abrir
- Verificar permisos de almacenamiento
- Revisar logs: `adb logcat | grep python`

---

## 📞 Soporte

Si tienes problemas:
1. Revisar los logs de compilación
2. Verificar que todas las dependencias estén instaladas
3. Consultar la documentación de Buildozer: https://buildozer.readthedocs.io/

---

**¡Listo! Tu aplicación Android está lista para usar** 📱✨

