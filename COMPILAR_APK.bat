@echo off
echo ====================================================
echo    COMPILADOR APK - SISTEMA GESTION ROPA ANDROID
echo ====================================================
echo.

REM Verificar si WSL está disponible
wsl --list >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ WSL (Windows Subsystem for Linux) no está instalado
    echo.
    echo 📥 OPCIONES PARA COMPILAR EL APK:
    echo.
    echo OPCION 1: Instalar WSL2 (Recomendado)
    echo   1. Abre PowerShell como Administrador
    echo   2. Ejecuta: wsl --install
    echo   3. Reinicia tu computadora
    echo   4. Vuelve a ejecutar este script
    echo.
    echo OPCION 2: Usar servicio online (Más fácil)
    echo   1. Ve a: https://github.com/kivy/buildozer
    echo   2. O usa GitHub Actions (ver COMPILAR_ONLINE.md)
    echo.
    echo OPCION 3: Usar Docker (si está instalado)
    echo   docker run -it -v "%cd%":/app kivy/buildozer buildozer android debug
    echo.
    pause
    exit /b 1
)

echo ✅ WSL detectado
echo.
echo 🚀 Iniciando compilación en WSL...
echo.
echo ⚠️  NOTA: La primera compilación puede tardar 30-60 minutos
echo    (descarga SDK, NDK y compila todo)
echo.

REM Cambiar al directorio android_app en WSL
wsl bash -c "cd /mnt/c/Users/temporal/Desktop/ULTIMATUM\ SISTEMA/SISTEMA\ GESTION\ ROPA\ -\ Para\ Negocio/android_app && bash compilar_apk.sh"

if %errorlevel% equ 0 (
    echo.
    echo ✅ APK compilado exitosamente!
    echo.
    echo 📱 El APK está en: android_app\bin\
    echo.
    echo Para instalar en tu celular:
    echo 1. Copia el archivo .apk a tu celular
    echo 2. Habilita "Fuentes desconocidas"
    echo 3. Abre el archivo .apk e instala
    echo.
) else (
    echo.
    echo ❌ Error durante la compilación
    echo Revisa los mensajes de error arriba
    echo.
)

pause

