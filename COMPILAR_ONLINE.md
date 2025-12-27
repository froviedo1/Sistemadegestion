# 🌐 Compilar APK Online (Sin Instalar Nada)

## Opción más fácil: Usar GitHub Actions (GRATIS)

Esta es la forma más fácil de compilar el APK sin instalar nada en tu computadora.

### Pasos:

1. **Crear cuenta en GitHub** (si no tienes):
   - Ve a: https://github.com
   - Crea una cuenta gratuita

2. **Subir el código a GitHub:**
   - Crea un nuevo repositorio
   - Sube la carpeta `android_app` completa

3. **Crear GitHub Actions:**
   - En tu repositorio, ve a "Actions"
   - Crea un nuevo workflow
   - Copia el contenido del archivo `.github/workflows/build.yml` (ver abajo)

4. **Esperar la compilación:**
   - GitHub compilará el APK automáticamente
   - Tarda unos 20-30 minutos
   - Al terminar, descarga el APK desde "Artifacts"

---

## 📝 Archivo de GitHub Actions

Crea el archivo: `.github/workflows/build.yml`

```yaml
name: Build Android APK

on:
  push:
    branches: [ main, master ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-latest
    
    steps:
    - name: Checkout code
      uses: actions/checkout@v3
      
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.9'
        
    - name: Install system dependencies
      run: |
        sudo apt-get update
        sudo apt-get install -y git zip unzip openjdk-11-jdk python3-pip
        sudo apt-get install -y autoconf libtool pkg-config zlib1g-dev
        sudo apt-get install -y libncurses5-dev libncursesw5-dev libtinfo5
        sudo apt-get install -y cmake libffi-dev libssl-dev
        
    - name: Install buildozer
      run: |
        pip install buildozer
        pip install cython
        
    - name: Build APK
      working-directory: ./android_app
      run: |
        buildozer android debug
        
    - name: Upload APK
      uses: actions/upload-artifact@v3
      with:
        name: app-debug
        path: android_app/bin/*.apk
```

---

## 🚀 Alternativa: Usar Bitrise (Más fácil aún)

1. Ve a: https://bitrise.io
2. Conecta tu repositorio de GitHub
3. Usa el template "Android"
4. Configura el build
5. ¡Listo! Bitrise compilará el APK automáticamente

---

## 📱 Después de Compilar

1. Descarga el APK desde GitHub Actions o Bitrise
2. Transfiere al celular Android
3. Habilita "Fuentes desconocidas"
4. Instala el APK

---

**Esta es la opción más fácil si no quieres instalar nada en tu PC** ✅

