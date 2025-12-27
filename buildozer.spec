[app]

# (str) Título de la aplicación
title = Sistema Gestión Ropa

# (str) Nombre del paquete
package.name = gestionropa

# (str) Dominio del paquete (necesario para Android/ios)
package.domain = com.gestionropa

# (str) Fuente donde se encuentra el código principal
source.dir = .

# (list) Lista de archivos fuente incluidos en el paquete
source.include_exts = py,png,jpg,kv,atlas,json

# (list) Lista de archivos a excluir del paquete
#source.exclude_exts = spec

# (list) Lista de directorios a excluir del paquete
#source.exclude_dirs = tests, bin, venv

# (str) Aplicación de entrada
source.main = main.py

# (str) Versión de la aplicación
version = 1.0

# (str) Versión del código
version.code = 1

# (list) Lista de requisitos de la aplicación
requirements = python3,kivy,sqlite3,android

# (str) Ícono de la aplicación
#icon.filename = %(source.dir)s/data/icon.png

# (str) Ícono de lanzador de Android
#presplash.filename = %(source.dir)s/data/presplash.png

# (str) Orientación de la pantalla (una de: landscape, portrait, all)
orientation = portrait

# (list) Lista de servicios a declarar
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT2_TO_PY

#
# OSX Specific
#

#
# author = Tu Nombre

# Cambiar el siguiente aspecto para que coincida con tu aplicación

# (str) Versión de Android a compilar
android.api = 30

# (str) Versión mínima de Android soportada
android.minapi = 21

# (str) Versión de Android SDK a usar
android.sdk = 30

# (str) Versión de Android NDK a usar
android.ndk = 23b

# (bool) Usar AndroidX en lugar de Android Support Library
android.gradle_dependencies = 

# (list) Permisos de Android
android.permissions = INTERNET,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# (int) Versión del código de Android
android.native_apis = armeabi-v7a,arm64-v8a,x86

# (bool) Habilitar AndroidX. Por defecto es False
#android.enable_androidx = False

# (list) Aplicaciones Java a compilar
#android.add_java_classes =

# (str) Nombre del archivo APK
#android.apk_name = %(title)s-%(version)s-%(version.code)s

#
# Python para android
#

# (str) Versión de Python a usar
#python.version = 3.9

# (str) Directorio de salida
#android.archs = armeabi-v7a,arm64-v8a,x86

#
# Buildozer
#

# (int) Nivel de log (0 = error only, 1 = info, 2 = debug (with command output))
log_level = 2

# (int) Mostrar warnings si se encuentran
#warn_on_root = 1

