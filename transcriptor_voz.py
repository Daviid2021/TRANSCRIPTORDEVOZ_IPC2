"""
Programa de Transcripción de Voz en Tiempo Real
Transcribe audio capturado del micrófono y guarda el resultado en un archivo de texto.
"""

import speech_recognition as sr
import datetime
import os
from pathlib import Path

class TranscriptorVoz:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.transcripcion_completa = []
        self.carpeta_salida = "transcripciones"
        
        # Crear carpeta para guardar transcripciones si no existe
        Path(self.carpeta_salida).mkdir(exist_ok=True)
        
    def ajustar_ruido_ambiente(self):
        """Ajusta el reconocedor al ruido ambiental"""
        print("🎤 Ajustando al ruido ambiente...")
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        print("✓ Ajuste completado\n")
    
    def transcribir_tiempo_real(self, idioma='es-ES', duracion_max=None):
        """
        Transcribe voz en tiempo real
        
        Args:
            idioma: Código del idioma (por defecto español de España)
                   Otros: 'es-MX' (México), 'en-US' (inglés), etc.
            duracion_max: Duración máxima en segundos (None = sin límite)
        """
        print("=" * 60)
        print("TRANSCRIPTOR DE VOZ EN TIEMPO REAL")
        print("=" * 60)
        print(f"Idioma: {idioma}")
        print("Presiona Ctrl+C para detener la grabación")
        print("=" * 60 + "\n")
        
        self.ajustar_ruido_ambiente()
        
        segmento = 1
        inicio = datetime.datetime.now()
        
        try:
            while True:
                # Verificar duración máxima
                if duracion_max:
                    tiempo_transcurrido = (datetime.datetime.now() - inicio).seconds
                    if tiempo_transcurrido >= duracion_max:
                        print(f"\n⏰ Tiempo máximo alcanzado ({duracion_max}s)")
                        break
                
                print(f"\n🎙️  Segmento {segmento} - Escuchando...")
                
                with sr.Microphone() as source:
                    try:
                        # Escuchar con timeout para permitir interrupciones
                        audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                        
                        print("   ⏳ Transcribiendo...")
                        
                        # Reconocer el audio usando Google Speech Recognition
                        texto = self.recognizer.recognize_google(audio, language=idioma)
                        
                        # Guardar con timestamp
                        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
                        entrada = f"[{timestamp}] {texto}"
                        
                        self.transcripcion_completa.append(entrada)
                        
                        print(f"   ✓ {entrada}")
                        
                        segmento += 1
                        
                    except sr.WaitTimeoutError:
                        print("   ⚠️  No se detectó voz, continuando...")
                        continue
                        
                    except sr.UnknownValueError:
                        print("   ⚠️  No se pudo entender el audio")
                        continue
                        
                    except sr.RequestError as e:
                        print(f"   ❌ Error en el servicio de reconocimiento: {e}")
                        break
                        
        except KeyboardInterrupt:
            print("\n\n🛑 Grabación detenida por el usuario")
        
        return self.transcripcion_completa
    
    def guardar_transcripcion(self, nombre_archivo=None):
        """
        Guarda la transcripción en un archivo de texto
        
        Args:
            nombre_archivo: Nombre del archivo (opcional)
        """
        if not self.transcripcion_completa:
            print("\n⚠️  No hay transcripción para guardar")
            return None
        
        # Generar nombre de archivo con timestamp si no se proporciona
        if nombre_archivo is None:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"transcripcion_{timestamp}.txt"
        
        # Asegurar que tenga extensión .txt
        if not nombre_archivo.endswith('.txt'):
            nombre_archivo += '.txt'
        
        ruta_completa = os.path.join(self.carpeta_salida, nombre_archivo)
        
        try:
            with open(ruta_completa, 'w', encoding='utf-8') as archivo:
                # Escribir encabezado
                archivo.write("=" * 70 + "\n")
                archivo.write("TRANSCRIPCIÓN DE VOZ\n")
                archivo.write(f"Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
                archivo.write(f"Total de segmentos: {len(self.transcripcion_completa)}\n")
                archivo.write("=" * 70 + "\n\n")
                
                # Escribir cada línea de transcripción
                for linea in self.transcripcion_completa:
                    archivo.write(linea + "\n")
                
                # Escribir resumen al final
                archivo.write("\n" + "=" * 70 + "\n")
                archivo.write("TEXTO COMPLETO (sin timestamps):\n")
                archivo.write("=" * 70 + "\n")
                
                texto_limpio = " ".join([
                    linea.split("] ", 1)[1] if "] " in linea else linea 
                    for linea in self.transcripcion_completa
                ])
                archivo.write(texto_limpio + "\n")
            
            print(f"\n✅ Transcripción guardada en: {ruta_completa}")
            return ruta_completa
            
        except Exception as e:
            print(f"\n❌ Error al guardar el archivo: {e}")
            return None
    
    def mostrar_estadisticas(self):
        """Muestra estadísticas de la transcripción"""
        if not self.transcripcion_completa:
            print("\n⚠️  No hay datos para mostrar")
            return
        
        texto_completo = " ".join([
            linea.split("] ", 1)[1] if "] " in linea else linea 
            for linea in self.transcripcion_completa
        ])
        
        print("\n" + "=" * 60)
        print("ESTADÍSTICAS DE LA TRANSCRIPCIÓN")
        print("=" * 60)
        print(f"Total de segmentos:     {len(self.transcripcion_completa)}")
        print(f"Total de palabras:      {len(texto_completo.split())}")
        print(f"Total de caracteres:    {len(texto_completo)}")
        print("=" * 60)


def main():
    """Función principal del programa"""
    print("\n" + "🎤" * 30)
    print("BIENVENIDO AL TRANSCRIPTOR DE VOZ")
    print("🎤" * 30 + "\n")
    
    transcriptor = TranscriptorVoz()
    
    # Menú de opciones
    print("Seleccione el idioma:")
    print("1. Español (España)")
    print("2. Español (México)")
    print("3. Español (América Latina)")
    print("4. Inglés (Estados Unidos)")
    print("5. Otro")
    
    try:
        opcion = input("\nOpción (1-5): ").strip()
        
        idiomas = {
            '1': 'es-ES',
            '2': 'es-MX',
            '3': 'es-LA',
            '4': 'en-US',
        }
        
        if opcion == '5':
            idioma = input("Ingrese el código de idioma (ej: es-ES, en-US): ").strip()
        else:
            idioma = idiomas.get(opcion, 'es-ES')
        
        print(f"\n✓ Idioma seleccionado: {idioma}")
        
        # Preguntar por duración
        duracion_input = input("\n¿Duración máxima en segundos? (Enter para sin límite): ").strip()
        duracion_max = int(duracion_input) if duracion_input.isdigit() else None
        
        # Iniciar transcripción
        input("\nPresione Enter para comenzar la grabación...")
        
        transcriptor.transcribir_tiempo_real(idioma=idioma, duracion_max=duracion_max)
        
        # Mostrar estadísticas
        transcriptor.mostrar_estadisticas()
        
        # Guardar transcripción
        guardar = input("\n¿Desea guardar la transcripción? (s/n): ").strip().lower()
        
        if guardar in ['s', 'si', 'sí', 'y', 'yes']:
            nombre = input("Nombre del archivo (Enter para automático): ").strip()
            nombre = nombre if nombre else None
            transcriptor.guardar_transcripcion(nombre)
            print("\n✅ Proceso completado exitosamente")
        else:
            print("\n⚠️  Transcripción no guardada")
        
    except KeyboardInterrupt:
        print("\n\n🛑 Programa interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()
