#!/bin/bash
# Script para compilar APK en Linux/WSL

echo "============================================"
echo "  COMPILADOR APK - SISTEMA GESTION ROPA"
echo "============================================"
echo ""

# Colores para output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Verificar Python
echo "🔍 Verificando Python..."
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python3 no está instalado${NC}"
    echo "Instala Python3: sudo apt-get install python3 python3-pip"
    exit 1
fi
echo -e "${GREEN}✅ Python3 encontrado${NC}"
python3 --version

# Verificar pip
echo ""
echo "🔍 Verificando pip..."
if ! command -v pip3 &> /dev/null; then
    echo "📦 Instalando pip..."
    sudo apt-get update
    sudo apt-get install -y python3-pip
fi
echo -e "${GREEN}✅ pip encontrado${NC}"

# Instalar buildozer si no está instalado
echo ""
echo "🔍 Verificando buildozer..."
if ! command -v buildozer &> /dev/null; then
    echo "📦 Instalando buildozer..."
    pip3 install --user buildozer
    export PATH=$PATH:~/.local/bin
    echo -e "${GREEN}✅ Buildozer instalado${NC}"
else
    echo -e "${GREEN}✅ Buildozer encontrado${NC}"
fi

# Instalar dependencias del sistema
echo ""
echo "📦 Instalando dependencias del sistema..."
echo -e "${YELLOW}⚠️  Esto puede tardar unos minutos...${NC}"

sudo apt-get update
sudo apt-get install -y \
    git zip unzip openjdk-11-jdk \
    python3-pip autoconf libtool pkg-config \
    zlib1g-dev libncurses5-dev libncursesw5-dev \
    libtinfo5 cmake libffi-dev libssl-dev \
    build-essential

echo -e "${GREEN}✅ Dependencias instaladas${NC}"

# Verificar que estamos en el directorio correcto
if [ ! -f "main.py" ]; then
    echo -e "${RED}❌ Error: main.py no encontrado${NC}"
    echo "Asegúrate de estar en el directorio android_app"
    exit 1
fi

# Verificar buildozer.spec
if [ ! -f "buildozer.spec" ]; then
    echo "📝 Inicializando buildozer..."
    buildozer init
fi

# Compilar APK
echo ""
echo "🚀 Iniciando compilación del APK..."
echo -e "${YELLOW}⚠️  ESTO PUEDE TARDAR 30-60 MINUTOS LA PRIMERA VEZ${NC}"
echo -e "${YELLOW}   (descarga Android SDK, NDK y compila todo)${NC}"
echo ""
echo "Presiona Ctrl+C para cancelar"
echo ""
sleep 3

# Compilar
buildozer android debug

# Verificar si se compiló correctamente
if [ -f "bin/*.apk" ]; then
    echo ""
    echo -e "${GREEN}✅✅✅ APK COMPILADO EXITOSAMENTE! ✅✅✅${NC}"
    echo ""
    echo "📱 Archivos APK generados en: bin/"
    ls -lh bin/*.apk 2>/dev/null || find bin -name "*.apk" -exec ls -lh {} \;
    echo ""
    echo "Para instalar en tu celular Android:"
    echo "1. Copia el archivo .apk a tu celular"
    echo "2. Habilita 'Fuentes desconocidas' en Configuración"
    echo "3. Abre el archivo .apk e instala"
    echo ""
else
    echo ""
    echo -e "${RED}❌ Error: No se encontró el APK compilado${NC}"
    echo "Revisa los mensajes de error arriba"
    exit 1
fi

