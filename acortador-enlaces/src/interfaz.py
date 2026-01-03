import customtkinter as ctk
from acortador_enlaces import guardar_enlace

# Configuración inicial de diseño (Tema oscuro, azul por defecto)
ctk.set_appearance_mode("Dark")  # Opciones: "System", "Dark", "Light"
ctk.set_default_color_theme("blue")  # Opciones: "blue", "green", "dark-blue"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        #Configuración de la ventana principal
        self.title("Acortador de Enlaces")
        self.geometry("500x400")
        self.resizable(False, False) # Evitar que deformen la ventana (ancho, alto)

        #Título
        self.titulo = ctk.CTkLabel(self, text="Acortador de Enlaces", font=("Roboto Medium", 24))
        # Pack() --> Añade el elemento a la ventana
        # pady --> Controla el espacio vertical (arriba del elemento) , controla espacio horizontal (abajo del elemento)
        self.titulo.pack(pady=(30, 20))

        #Campo de Entrada (Input)
        self.entrada_url = ctk.CTkEntry(self, placeholder_text="Pega tu URL larga aquí...", width=400, height=40)
        self.entrada_url.pack(pady=10)

        #Botón de Acción
        self.btn_acortar = ctk.CTkButton(self, text="Acortar URL", command=self.evento_acortar, width=200, height=40)
        self.btn_acortar.pack(pady=10)

        #Mensajes de Estado / Resultado
        self.lbl_resultado = ctk.CTkLabel(self, text="", text_color="gray")
        self.lbl_resultado.pack(pady=(20, 5))

        #Campo de Salida (Solo lectura para copiar fácil)
        self.salida_url = ctk.CTkEntry(self, width=300, state="disabled", fg_color="transparent", border_width=0, justify="center")
        self.salida_url.pack(pady=5)

        #Botón Copiar
        self.btn_copiar = ctk.CTkButton(self, text="Copiar", command=self.evento_copiar, width=100, fg_color="gray", state="disabled")
        self.btn_copiar.pack(pady=10)

    def evento_acortar(self):
        """Se ejecuta al hacer click en 'Acortar URL'"""
        url_original = self.entrada_url.get()
        
        if not url_original:
            self.lbl_resultado.configure(text="¡Por favor escribe una URL!", text_color="red")
            return

        # Llamamos a nuestra lógica refactorizada
        resultado = guardar_enlace(url_original)

        if "Error" in resultado:
            self.lbl_resultado.configure(text=resultado, text_color="red")
        else:
            # Éxito
            self.lbl_resultado.configure(text="¡Enlace acortado con éxito!", text_color="green")
            
            # Mostrar resultado en el campo de salida
            self.salida_url.configure(state="normal")
            self.salida_url.delete(0, "end")
            self.salida_url.insert(0, resultado)
            self.salida_url.configure(state="readonly") # Lo hacemos solo lectura de nuevo
            
            # Habilitar botón copiar
            self.btn_copiar.configure(state="normal", fg_color="#3B8ED0")

    def evento_copiar(self):
        """Copia el texto del resultado al portapapeles"""
        texto_a_copiar = self.salida_url.get()
        if texto_a_copiar:
            # Usamos el mecanismo interno de tkinter para copiar
            self.clipboard_clear()
            self.clipboard_append(texto_a_copiar)
            self.update() # Refrescar
            
            # Feedback visual
            original_text = self.btn_copiar.cget("text")
            self.btn_copiar.configure(text="¡Copiado!")
            self.after(2000, lambda: self.btn_copiar.configure(text=original_text))
