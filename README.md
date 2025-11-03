# Transcriptor de Voz en Tiempo Real

Programa en Python que transcribe voz en tiempo real usando el micrófono y genera archivos de texto para análisis posterior.

## 📋 Características

- ✅ Transcripción de voz en tiempo real
- ✅ Soporte para múltiples idiomas (español, inglés, etc.)
- ✅ Generación automática de archivos de texto con timestamps
- ✅ Ajuste automático al ruido ambiente
- ✅ Estadísticas de transcripción (palabras, caracteres, segmentos)
- ✅ Organización automática en carpeta de transcripciones
- ✅ Control de duración máxima opcional

## 🔧 Requisitos

- Python 3.7 o superior
- Micrófono funcional
- Conexión a Internet (para el servicio de reconocimiento de Google)

## 📦 Instalación

### Opción 1: Instalación Automática (Recomendado - Windows)

```powershell
.\instalar.ps1
```

Si obtienes un error de permisos, ejecuta primero:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Opción 2: Instalación Manual

#### 1. Instalar dependencias

```powershell
pip install -r requirements.txt
```

#### 2. Instalación de PyAudio (Windows)

Si tienes problemas instalando PyAudio, usa:

```powershell
pip install pipwin
pipwin install pyaudio
```

O descarga el wheel apropiado desde:
https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio

#### 3. Para Linux/Mac

```bash
# Linux (Ubuntu/Debian)
sudo apt-get install portaudio19-dev python3-pyaudio
pip install -r requirements.txt

# Mac
brew install portaudio
pip install -r requirements.txt
```

## 🚀 Uso

### Inicio Rápido

**⭐ INTERFAZ GRÁFICA (Lo más fácil - RECOMENDADO):**
```powershell
python transcriptor_gui.py
```
¡Ventana moderna con botones! No necesitas escribir comandos.

**Para transcripción en terminal (completa):**
```powershell
python transcriptor_voz.py
```

**Para transcripción simple (una grabación corta):**
```powershell
python transcriptor_simple.py
```

**Para análisis avanzado:**
```powershell
python transcriptor_avanzado.py
```

**Si PyAudio no funciona:**
```powershell
python transcriptor_sin_pyaudio.py
```

### Uso paso a paso (transcriptor_voz.py):

1. Ejecuta el programa
2. Selecciona el idioma de transcripción
3. Opcionalmente, establece una duración máxima
4. Presiona Enter para comenzar a grabar
5. Habla claramente cerca del micrófono
6. Presiona `Ctrl+C` para detener
7. Revisa las estadísticas
8. Guarda la transcripción con un nombre personalizado

### Consejos para Mejor Transcripción:

✅ Habla claramente y a velocidad normal
✅ Reduce el ruido de fondo
✅ Coloca el micrófono cerca (20-30 cm)
✅ Usa un micrófono de calidad si es posible
✅ Espera 2 segundos después de iniciar antes de hablar

## 📁 Estructura de Archivos

```
IPC2/
├── transcriptor_gui.py          # ⭐ INTERFAZ GRÁFICA (Lo más fácil)
├── transcriptor_voz.py          # Programa principal (terminal interactivo)
├── transcriptor_simple.py       # Versión simplificada
├── transcriptor_avanzado.py     # Versión con análisis y múltiples formatos
├── transcriptor_sin_pyaudio.py  # Versión alternativa (sin PyAudio)
├── requirements.txt             # Dependencias
├── instalar.ps1                 # Script de instalación (Windows)
├── instalar_inteligente.bat     # Instalador automático avanzado
├── README.md                    # Este archivo
├── GUIA_INTERFAZ.md            # Guía de la interfaz gráfica
└── transcripciones/             # Carpeta con transcripciones (se crea automáticamente)
    ├── transcripcion_20251102_143022.txt
    ├── transcripcion_20251102_143022.json
    ├── transcripcion_20251102_143022.html
    └── ...
```

## 📝 Versiones Disponibles

### 1. `transcriptor_gui.py` ⭐ (RECOMENDADO para principiantes)
- **Interfaz gráfica moderna** con botones y ventanas
- Selector visual de idiomas
- Botones grandes e intuitivos
- Estadísticas en tiempo real
- Ideal para usuarios no técnicos
- **¡Lo más fácil de usar!**

### 2. `transcriptor_voz.py` (Terminal - Completo)
- Transcripción en tiempo real con control total
- Menú interactivo de idiomas
- Control de duración opcional
- Estadísticas detalladas
- Para usuarios que prefieren la terminal

### 3. `transcriptor_simple.py` (Terminal - Básico)
- Versión básica para pruebas rápidas
- Transcribe un solo segmento
- Ideal para aprender el código

### 4. `transcriptor_avanzado.py` (Terminal - Análisis)
- Análisis de frecuencia de palabras
- Exportación en TXT, JSON y HTML
- Estadísticas avanzadas
- Reporte visual en HTML

### 5. `transcriptor_sin_pyaudio.py` (Alternativa)
- Versión que NO requiere PyAudio
- Usa sounddevice como alternativa
- Para cuando PyAudio no se puede instalar

## 🎯 Ejemplo de Uso Programático

```python
from transcriptor_voz import TranscriptorVoz

# Crear instancia
transcriptor = TranscriptorVoz()

# Transcribir por 30 segundos en español
transcriptor.transcribir_tiempo_real(idioma='es-ES', duracion_max=30)

# Mostrar estadísticas
transcriptor.mostrar_estadisticas()

# Guardar con nombre personalizado
transcriptor.guardar_transcripcion('mi_reunion.txt')
```

## 🌍 Códigos de Idioma

- `es-ES` - Español (España)
- `es-MX` - Español (México)
- `es-LA` - Español (América Latina)
- `en-US` - Inglés (Estados Unidos)
- `en-GB` - Inglés (Reino Unido)
- `fr-FR` - Francés
- `de-DE` - Alemán
- `it-IT` - Italiano
- `pt-BR` - Portugués (Brasil)

## 📄 Formato del Archivo de Salida

```
======================================================================
TRANSCRIPCIÓN DE VOZ
Fecha: 02/11/2025 14:30:45
Total de segmentos: 5
======================================================================

[14:30:50] Hola este es un ejemplo de transcripción
[14:31:05] El programa funciona en tiempo real
[14:31:20] Y guarda todo en un archivo de texto

======================================================================
TEXTO COMPLETO (sin timestamps):
======================================================================
Hola este es un ejemplo de transcripción El programa funciona en tiempo real Y guarda todo en un archivo de texto
```

## 🛠️ Solución de Problemas

### Error: "No module named 'pyaudio'"
- En Windows: usa `pipwin install pyaudio`
- En Linux: `sudo apt-get install portaudio19-dev python3-pyaudio`
- En Mac: `brew install portaudio` luego `pip install pyaudio`

### Error: "WaitTimeoutError"
- Normal si no hay voz detectada, el programa continúa automáticamente

### Error: "RequestError"
- Verifica tu conexión a Internet
- El servicio de Google puede estar temporalmente no disponible

### Audio no se detecta:
- Verifica que tu micrófono esté configurado como dispositivo predeterminado
- Ajusta el volumen del micrófono en la configuración del sistema
- Habla más cerca del micrófono

## 📊 Funcionalidades Adicionales

### Ajuste Automático de Ruido
El programa automáticamente ajusta la sensibilidad según el ruido ambiente en los primeros 2 segundos.

### Timestamps
Cada segmento transcrito incluye un timestamp para análisis temporal posterior.

### Estadísticas
Al finalizar, obtienes:
- Número de segmentos grabados
- Total de palabras
- Total de caracteres

## 🔒 Privacidad

Este programa usa la API de Google Speech Recognition, que envía audio a los servidores de Google para procesamiento. No se almacena audio localmente, solo el texto transcrito.

## 📝 Licencia

Este proyecto es de código abierto para uso educativo.

## 👨‍💻 Autor

Desarrollado para el curso IPC2

## 🤝 Contribuciones

Las mejoras y sugerencias son bienvenidas.
# TRANSCRIPTORDEVOZ_IPC2
