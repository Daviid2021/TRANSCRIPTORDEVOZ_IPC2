"""
Transcriptor de Voz - Interfaz Gráfica
Aplicación con ventana moderna para transcribir voz en tiempo real
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import speech_recognition as sr
import threading
import datetime
import os
from pathlib import Path

class TranscriptorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎤 Transcriptor de Voz en Tiempo Real")
        self.root.geometry("800x600")
        self.root.configure(bg='#2c3e50')
        
        # Variables
        self.recognizer = sr.Recognizer()
        self.transcripciones = []
        self.grabando = False
        self.carpeta_salida = "transcripciones"
        Path(self.carpeta_salida).mkdir(exist_ok=True)
        
        # Crear interfaz
        self.crear_interfaz()
        
    def crear_interfaz(self):
        """Crea todos los elementos de la interfaz"""
        
        # ===== TÍTULO =====
        titulo_frame = tk.Frame(self.root, bg='#34495e', height=80)
        titulo_frame.pack(fill=tk.X, padx=10, pady=10)
        titulo_frame.pack_propagate(False)
        
        titulo = tk.Label(
            titulo_frame, 
            text="🎤 TRANSCRIPTOR DE VOZ",
            font=('Arial', 24, 'bold'),
            bg='#34495e',
            fg='white'
        )
        titulo.pack(pady=20)
        
        # ===== PANEL DE CONTROL =====
        control_frame = tk.Frame(self.root, bg='#2c3e50')
        control_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Selector de idioma
        tk.Label(
            control_frame,
            text="Idioma:",
            font=('Arial', 11),
            bg='#2c3e50',
            fg='white'
        ).grid(row=0, column=0, padx=5, pady=5, sticky='w')
        
        self.idioma_var = tk.StringVar(value='es-ES')
        idiomas = [
            ('Español (España)', 'es-ES'),
            ('Español (México)', 'es-MX'),
            ('Español (Latinoamérica)', 'es-LA'),
            ('Inglés (USA)', 'en-US'),
            ('Inglés (UK)', 'en-GB'),
            ('Francés', 'fr-FR'),
            ('Alemán', 'de-DE'),
            ('Italiano', 'it-IT'),
            ('Portugués', 'pt-BR')
        ]
        
        self.idioma_combo = ttk.Combobox(
            control_frame,
            textvariable=self.idioma_var,
            values=[f"{nombre} ({codigo})" for nombre, codigo in idiomas],
            width=30,
            state='readonly'
        )
        self.idioma_combo.current(0)
        self.idioma_combo.grid(row=0, column=1, padx=5, pady=5)
        
        # Botones de control
        botones_frame = tk.Frame(control_frame, bg='#2c3e50')
        botones_frame.grid(row=0, column=2, padx=20)
        
        self.btn_iniciar = tk.Button(
            botones_frame,
            text="▶ Iniciar Grabación",
            command=self.iniciar_grabacion,
            bg='#27ae60',
            fg='white',
            font=('Arial', 11, 'bold'),
            width=18,
            height=2,
            cursor='hand2'
        )
        self.btn_iniciar.grid(row=0, column=0, padx=5)
        
        self.btn_detener = tk.Button(
            botones_frame,
            text="⬛ Detener",
            command=self.detener_grabacion,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 11, 'bold'),
            width=12,
            height=2,
            state=tk.DISABLED,
            cursor='hand2'
        )
        self.btn_detener.grid(row=0, column=1, padx=5)
        
        # ===== INDICADOR DE ESTADO =====
        self.estado_frame = tk.Frame(self.root, bg='#34495e', height=40)
        self.estado_frame.pack(fill=tk.X, padx=20, pady=5)
        self.estado_frame.pack_propagate(False)
        
        self.estado_label = tk.Label(
            self.estado_frame,
            text="● Listo para grabar",
            font=('Arial', 12),
            bg='#34495e',
            fg='#95a5a6'
        )
        self.estado_label.pack(pady=8)
        
        # ===== ÁREA DE TRANSCRIPCIÓN =====
        texto_frame = tk.Frame(self.root, bg='#2c3e50')
        texto_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tk.Label(
            texto_frame,
            text="📝 Transcripción:",
            font=('Arial', 12, 'bold'),
            bg='#2c3e50',
            fg='white'
        ).pack(anchor='w', pady=(0, 5))
        
        self.texto_area = scrolledtext.ScrolledText(
            texto_frame,
            wrap=tk.WORD,
            font=('Consolas', 11),
            bg='#ecf0f1',
            fg='#2c3e50',
            height=15,
            padx=10,
            pady=10
        )
        self.texto_area.pack(fill=tk.BOTH, expand=True)
        
        # ===== PANEL DE ESTADÍSTICAS =====
        stats_frame = tk.Frame(self.root, bg='#34495e', height=60)
        stats_frame.pack(fill=tk.X, padx=20, pady=10)
        stats_frame.pack_propagate(False)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="Segmentos: 0  |  Palabras: 0  |  Caracteres: 0",
            font=('Arial', 10),
            bg='#34495e',
            fg='white'
        )
        self.stats_label.pack(pady=15)
        
        # ===== BOTONES DE ACCIÓN =====
        acciones_frame = tk.Frame(self.root, bg='#2c3e50')
        acciones_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Button(
            acciones_frame,
            text="💾 Guardar",
            command=self.guardar_transcripcion,
            bg='#3498db',
            fg='white',
            font=('Arial', 10, 'bold'),
            width=15,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            acciones_frame,
            text="🗑️ Limpiar",
            command=self.limpiar_texto,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 10, 'bold'),
            width=15,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            acciones_frame,
            text="📂 Abrir Carpeta",
            command=self.abrir_carpeta,
            bg='#9b59b6',
            fg='white',
            font=('Arial', 10, 'bold'),
            width=15,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            acciones_frame,
            text="❌ Salir",
            command=self.salir,
            bg='#c0392b',
            fg='white',
            font=('Arial', 10, 'bold'),
            width=15,
            cursor='hand2'
        ).pack(side=tk.RIGHT, padx=5)
    
    def iniciar_grabacion(self):
        """Inicia la grabación en un hilo separado"""
        if not self.grabando:
            self.grabando = True
            self.btn_iniciar.config(state=tk.DISABLED)
            self.btn_detener.config(state=tk.NORMAL)
            self.estado_label.config(text="🔴 Grabando...", fg='#e74c3c')
            
            # Iniciar en thread para no bloquear la UI
            thread = threading.Thread(target=self.grabar_audio, daemon=True)
            thread.start()
    
    def detener_grabacion(self):
        """Detiene la grabación"""
        self.grabando = False
        self.btn_iniciar.config(state=tk.NORMAL)
        self.btn_detener.config(state=tk.DISABLED)
        self.estado_label.config(text="● Grabación detenida", fg='#95a5a6')
    
    def grabar_audio(self):
        """Graba y transcribe audio continuamente"""
        # Obtener código de idioma
        idioma_texto = self.idioma_var.get()
        idioma = idioma_texto.split('(')[1].strip(')')
        
        # Ajustar al ruido ambiente
        self.actualizar_estado("🎤 Ajustando al ruido ambiente...")
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
        except Exception as e:
            self.mostrar_error(f"Error con el micrófono: {e}")
            self.detener_grabacion()
            return
        
        segmento = len(self.transcripciones) + 1
        
        while self.grabando:
            try:
                self.actualizar_estado(f"🎙️ Segmento {segmento} - Escuchando...")
                
                with sr.Microphone() as source:
                    try:
                        audio = self.recognizer.listen(source, timeout=3, phrase_time_limit=10)
                        
                        self.actualizar_estado("⏳ Transcribiendo...")
                        
                        texto = self.recognizer.recognize_google(audio, language=idioma)
                        
                        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
                        entrada = f"[{timestamp}] {texto}"
                        
                        # Agregar a la lista y mostrar
                        self.transcripciones.append(entrada)
                        self.agregar_texto(entrada + "\n")
                        self.actualizar_estadisticas()
                        
                        segmento += 1
                        
                    except sr.WaitTimeoutError:
                        continue
                    except sr.UnknownValueError:
                        self.actualizar_estado("⚠️ No se pudo entender el audio")
                        continue
                    except sr.RequestError as e:
                        self.mostrar_error(f"Error del servicio: {e}")
                        break
                        
            except Exception as e:
                self.mostrar_error(f"Error: {e}")
                break
        
        self.actualizar_estado("● Grabación finalizada")
    
    def actualizar_estado(self, texto):
        """Actualiza el label de estado"""
        self.root.after(0, lambda: self.estado_label.config(text=texto))
    
    def agregar_texto(self, texto):
        """Agrega texto al área de transcripción"""
        def _agregar():
            self.texto_area.insert(tk.END, texto)
            self.texto_area.see(tk.END)
        self.root.after(0, _agregar)
    
    def actualizar_estadisticas(self):
        """Actualiza las estadísticas"""
        texto_completo = " ".join([
            linea.split("] ", 1)[1] if "] " in linea else linea 
            for linea in self.transcripciones
        ])
        
        segmentos = len(self.transcripciones)
        palabras = len(texto_completo.split())
        caracteres = len(texto_completo)
        
        stats = f"Segmentos: {segmentos}  |  Palabras: {palabras}  |  Caracteres: {caracteres}"
        self.root.after(0, lambda: self.stats_label.config(text=stats))
    
    def guardar_transcripcion(self):
        """Guarda la transcripción en un archivo"""
        if not self.transcripciones:
            messagebox.showwarning("Advertencia", "No hay transcripción para guardar")
            return
        
        # Diálogo para guardar archivo
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        nombre_default = f"transcripcion_{timestamp}.txt"
        
        archivo = filedialog.asksaveasfilename(
            initialdir=self.carpeta_salida,
            initialfile=nombre_default,
            defaultextension=".txt",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        
        if archivo:
            try:
                with open(archivo, 'w', encoding='utf-8') as f:
                    f.write("=" * 70 + "\n")
                    f.write("TRANSCRIPCIÓN DE VOZ\n")
                    f.write(f"Fecha: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
                    f.write(f"Total de segmentos: {len(self.transcripciones)}\n")
                    f.write("=" * 70 + "\n\n")
                    
                    for linea in self.transcripciones:
                        f.write(linea + "\n")
                
                messagebox.showinfo("Éxito", f"Transcripción guardada en:\n{archivo}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo guardar el archivo:\n{e}")
    
    def limpiar_texto(self):
        """Limpia el área de texto"""
        if self.transcripciones:
            respuesta = messagebox.askyesno(
                "Confirmar", 
                "¿Estás seguro de limpiar toda la transcripción?"
            )
            if respuesta:
                self.texto_area.delete(1.0, tk.END)
                self.transcripciones.clear()
                self.actualizar_estadisticas()
    
    def abrir_carpeta(self):
        """Abre la carpeta de transcripciones"""
        ruta = os.path.abspath(self.carpeta_salida)
        if os.path.exists(ruta):
            os.startfile(ruta)
        else:
            messagebox.showwarning("Advertencia", "La carpeta aún no existe")
    
    def mostrar_error(self, mensaje):
        """Muestra un error"""
        self.root.after(0, lambda: messagebox.showerror("Error", mensaje))
    
    def salir(self):
        """Cierra la aplicación"""
        if self.grabando:
            self.detener_grabacion()
        
        if self.transcripciones:
            respuesta = messagebox.askyesnocancel(
                "Salir",
                "¿Deseas guardar la transcripción antes de salir?"
            )
            if respuesta is None:  # Cancelar
                return
            elif respuesta:  # Sí
                self.guardar_transcripcion()
        
        self.root.quit()


def main():
    """Función principal"""
    root = tk.Tk()
    app = TranscriptorGUI(root)
    root.protocol("WM_DELETE_WINDOW", app.salir)
    root.mainloop()


if __name__ == "__main__":
    main()
