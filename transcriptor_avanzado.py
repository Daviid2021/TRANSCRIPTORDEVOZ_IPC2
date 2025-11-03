"""
Ejemplo Avanzado de Transcripción de Voz
Incluye análisis de texto y exportación en múltiples formatos
"""

import speech_recognition as sr
import datetime
import json
import os
from collections import Counter
from pathlib import Path

class TranscriptorAvanzado:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.transcripciones = []
        
    def transcribir_continuo(self, duracion_segundos=30, idioma='es-ES'):
        """Transcribe continuamente durante un tiempo específico"""
        print(f"🎤 Iniciando transcripción continua por {duracion_segundos} segundos...")
        print("=" * 60)
        
        # Ajustar ruido ambiente
        with sr.Microphone() as source:
            print("Ajustando al ruido ambiente...")
            self.recognizer.adjust_for_ambient_noise(source, duration=2)
        
        inicio = datetime.datetime.now()
        segmento = 1
        
        while (datetime.datetime.now() - inicio).seconds < duracion_segundos:
            tiempo_restante = duracion_segundos - (datetime.datetime.now() - inicio).seconds
            print(f"\n[Segmento {segmento}] Tiempo restante: {tiempo_restante}s")
            
            try:
                with sr.Microphone() as source:
                    audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=5)
                    
                    try:
                        texto = self.recognizer.recognize_google(audio, language=idioma)
                        timestamp = datetime.datetime.now()
                        
                        self.transcripciones.append({
                            'segmento': segmento,
                            'timestamp': timestamp,
                            'texto': texto,
                            'idioma': idioma
                        })
                        
                        print(f"✓ [{timestamp.strftime('%H:%M:%S')}] {texto}")
                        segmento += 1
                        
                    except sr.UnknownValueError:
                        print("⚠️  Audio no reconocible")
                    except sr.RequestError as e:
                        print(f"❌ Error: {e}")
                        break
                        
            except sr.WaitTimeoutError:
                continue
        
        print("\n✅ Transcripción completada")
        return self.transcripciones
    
    def analizar_texto(self):
        """Analiza el texto transcrito"""
        if not self.transcripciones:
            print("No hay transcripciones para analizar")
            return None
        
        # Combinar todo el texto
        texto_completo = " ".join([t['texto'] for t in self.transcripciones])
        palabras = texto_completo.lower().split()
        
        # Análisis
        analisis = {
            'total_segmentos': len(self.transcripciones),
            'total_palabras': len(palabras),
            'total_caracteres': len(texto_completo),
            'palabras_unicas': len(set(palabras)),
            'palabras_frecuentes': Counter(palabras).most_common(10),
            'duracion_total': (
                self.transcripciones[-1]['timestamp'] - 
                self.transcripciones[0]['timestamp']
            ).seconds if len(self.transcripciones) > 1 else 0,
            'promedio_palabras_por_segmento': round(len(palabras) / len(self.transcripciones), 2)
        }
        
        return analisis
    
    def mostrar_analisis(self):
        """Muestra el análisis en consola"""
        analisis = self.analizar_texto()
        
        if not analisis:
            return
        
        print("\n" + "=" * 60)
        print("ANÁLISIS DE LA TRANSCRIPCIÓN")
        print("=" * 60)
        print(f"Total de segmentos:              {analisis['total_segmentos']}")
        print(f"Total de palabras:               {analisis['total_palabras']}")
        print(f"Palabras únicas:                 {analisis['palabras_unicas']}")
        print(f"Total de caracteres:             {analisis['total_caracteres']}")
        print(f"Duración total:                  {analisis['duracion_total']} segundos")
        print(f"Promedio palabras/segmento:      {analisis['promedio_palabras_por_segmento']}")
        
        print(f"\nPalabras más frecuentes:")
        for palabra, frecuencia in analisis['palabras_frecuentes']:
            print(f"  • {palabra}: {frecuencia} veces")
        
        print("=" * 60)
    
    def exportar_txt(self, nombre_archivo):
        """Exporta a formato TXT"""
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write("TRANSCRIPCIÓN DE VOZ\n")
            f.write("=" * 70 + "\n\n")
            
            for t in self.transcripciones:
                f.write(f"[{t['timestamp'].strftime('%H:%M:%S')}] {t['texto']}\n")
            
            # Análisis
            analisis = self.analizar_texto()
            f.write("\n" + "=" * 70 + "\n")
            f.write("ANÁLISIS\n")
            f.write("=" * 70 + "\n")
            f.write(f"Total de palabras: {analisis['total_palabras']}\n")
            f.write(f"Palabras únicas: {analisis['palabras_unicas']}\n")
            f.write(f"Duración: {analisis['duracion_total']}s\n")
        
        print(f"✅ Exportado a TXT: {nombre_archivo}")
    
    def exportar_json(self, nombre_archivo):
        """Exporta a formato JSON"""
        datos = {
            'fecha_creacion': datetime.datetime.now().isoformat(),
            'transcripciones': [
                {
                    'segmento': t['segmento'],
                    'timestamp': t['timestamp'].isoformat(),
                    'texto': t['texto'],
                    'idioma': t['idioma']
                }
                for t in self.transcripciones
            ],
            'analisis': self.analizar_texto()
        }
        
        # Convertir Counter a dict para JSON
        if 'palabras_frecuentes' in datos['analisis']:
            datos['analisis']['palabras_frecuentes'] = dict(
                datos['analisis']['palabras_frecuentes']
            )
        
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Exportado a JSON: {nombre_archivo}")
    
    def exportar_html(self, nombre_archivo):
        """Exporta a formato HTML"""
        analisis = self.analizar_texto()
        
        html = f"""<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Transcripción de Voz</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            max-width: 900px;
            margin: 40px auto;
            padding: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        .transcripcion {{
            background-color: white;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .segmento {{
            padding: 10px;
            margin: 10px 0;
            border-left: 4px solid #3498db;
            background-color: #ecf0f1;
        }}
        .timestamp {{
            color: #7f8c8d;
            font-size: 0.9em;
            font-weight: bold;
        }}
        .analisis {{
            background-color: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .stat {{
            display: inline-block;
            margin: 10px;
            padding: 15px;
            background-color: #3498db;
            color: white;
            border-radius: 5px;
            min-width: 150px;
        }}
        .stat-value {{
            font-size: 2em;
            font-weight: bold;
        }}
        .stat-label {{
            font-size: 0.9em;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📝 Transcripción de Voz</h1>
        <p>Generado: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</p>
    </div>
    
    <div class="transcripcion">
        <h2>Transcripción Completa</h2>
"""
        
        for t in self.transcripciones:
            html += f"""
        <div class="segmento">
            <span class="timestamp">[{t['timestamp'].strftime('%H:%M:%S')}]</span>
            {t['texto']}
        </div>
"""
        
        html += f"""
    </div>
    
    <div class="analisis">
        <h2>Análisis</h2>
        <div style="text-align: center;">
            <div class="stat">
                <div class="stat-value">{analisis['total_palabras']}</div>
                <div class="stat-label">Palabras</div>
            </div>
            <div class="stat">
                <div class="stat-value">{analisis['palabras_unicas']}</div>
                <div class="stat-label">Palabras Únicas</div>
            </div>
            <div class="stat">
                <div class="stat-value">{analisis['total_segmentos']}</div>
                <div class="stat-label">Segmentos</div>
            </div>
            <div class="stat">
                <div class="stat-value">{analisis['duracion_total']}s</div>
                <div class="stat-label">Duración</div>
            </div>
        </div>
        
        <h3>Palabras Más Frecuentes</h3>
        <ul>
"""
        
        for palabra, frecuencia in analisis['palabras_frecuentes']:
            html += f"            <li><strong>{palabra}</strong>: {frecuencia} veces</li>\n"
        
        html += """
        </ul>
    </div>
</body>
</html>
"""
        
        with open(nombre_archivo, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"✅ Exportado a HTML: {nombre_archivo}")


def main():
    print("=" * 60)
    print("TRANSCRIPTOR DE VOZ AVANZADO")
    print("=" * 60)
    
    transcriptor = TranscriptorAvanzado()
    
    try:
        duracion = int(input("\nDuración de la grabación (segundos): "))
        
        idioma = input("Código de idioma (Enter para es-ES): ").strip() or 'es-ES'
        
        input("\nPresiona Enter para comenzar...")
        
        # Transcribir
        transcriptor.transcribir_continuo(duracion, idioma)
        
        # Mostrar análisis
        transcriptor.mostrar_analisis()
        
        # Exportar
        print("\n" + "=" * 60)
        print("OPCIONES DE EXPORTACIÓN")
        print("=" * 60)
        
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Crear carpeta de salida
        Path("transcripciones").mkdir(exist_ok=True)
        
        # Exportar en todos los formatos
        base_nombre = f"transcripciones/transcripcion_{timestamp}"
        
        transcriptor.exportar_txt(f"{base_nombre}.txt")
        transcriptor.exportar_json(f"{base_nombre}.json")
        transcriptor.exportar_html(f"{base_nombre}.html")
        
        print("\n✅ Proceso completado exitosamente")
        print(f"📁 Archivos guardados en: transcripciones/")
        
    except KeyboardInterrupt:
        print("\n\n🛑 Proceso interrumpido")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    
    input("\nPresiona Enter para salir...")


if __name__ == "__main__":
    main()
