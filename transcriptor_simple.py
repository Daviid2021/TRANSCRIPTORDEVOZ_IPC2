"""
Ejemplo Simple de Transcripción de Voz
Versión simplificada para pruebas rápidas
"""

import speech_recognition as sr
import datetime

def transcripcion_simple():
    """Transcribe un segmento de audio y lo guarda"""
    
    # Inicializar reconocedor
    recognizer = sr.Recognizer()
    
    print("=" * 50)
    print("TRANSCRIPTOR DE VOZ SIMPLE")
    print("=" * 50)
    
    # Ajustar al ruido ambiente
    print("\n🎤 Preparando micrófono...")
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
    
    print("✓ Listo para grabar")
    print("\n🎙️  Habla ahora (máximo 10 segundos)...")
    
    try:
        # Capturar audio
        with sr.Microphone() as source:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        
        print("⏳ Transcribiendo...")
        
        # Transcribir
        texto = recognizer.recognize_google(audio, language='es-ES')
        
        print(f"\n✓ Texto transcrito:\n{texto}")
        
        # Guardar en archivo
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_archivo = f"transcripcion_simple_{timestamp}.txt"
        
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(f"Transcripción - {datetime.datetime.now()}\n")
            f.write("=" * 50 + "\n\n")
            f.write(texto)
        
        print(f"\n✅ Guardado en: {nombre_archivo}")
        
    except sr.WaitTimeoutError:
        print("❌ No se detectó voz")
    except sr.UnknownValueError:
        print("❌ No se pudo entender el audio")
    except sr.RequestError as e:
        print(f"❌ Error del servicio: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    transcripcion_simple()
    input("\nPresiona Enter para salir...")
