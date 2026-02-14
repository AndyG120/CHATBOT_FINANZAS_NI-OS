import tkinter as tk
from tkinter import scrolledtext

# --------- Lógica del chatbot ---------

def responder(pregunta):
    pregunta = pregunta.lower()

    if "forward" in pregunta and "que" in pregunta:
        return ("¡Imagina esto! 😄\n\n"
                "Un forward es como hacer una promesa hoy para comprar algo después "
                "a un precio que ya dejamos decidido.\n\n"
                "Es como cuando acuerdas con un amigo comprarle su juguete mañana "
                "por $5. ¡Ese será el precio pase lo que pase!")

    elif "sirve" in pregunta or "para que" in pregunta:
        return ("Sirve para que las empresas no tengan sustos 😱.\n\n"
                "Así saben desde hoy cuánto van a pagar en el futuro.")

    elif "cobertura" in pregunta:
        return ("La cobertura es como usar un paraguas ☔.\n"
                "No evita que llueva…\n"
                "¡pero evita que te mojes!\n\n"
                "El forward protege cuando los precios cambian.")

    elif "riesgo" in pregunta or "importante" in pregunta:
        return ("Si no usan forward es como salir sin paraguas 🌧️.\n\n"
                "El precio puede cambiar mucho y causar problemas.\n"
                "Por eso el forward ayuda a estar tranquilos.")

    elif "ejemplo" in pregunta:
        return ("¡Ejemplo! 🎯\n\n"
                "Una empresa necesita dólares en 3 meses.\n"
                "Tiene miedo de que suban 😬.\n\n"
                "Entonces hoy acuerda el precio.\n"
                "Así ya sabe cuánto pagará.\n"
                "¡Sin sorpresas!")

    else:
        return ("No entendí la pregunta. Puedes preguntarme:\n"
                "👉 ¿Qué es un forward?\n"
                "👉 ¿Para qué sirve?\n"
                "👉 Dame un ejemplo\n"
                "👉 ¿Qué es cobertura?\n"
                "👉 ¿Por qué es importante?\n"
                )

# --------- Función enviar mensaje ---------

def escribir_chat(texto, tag):
    chat.configure(state="normal")     # habilita temporalmente
    chat.insert(tk.END, texto, tag)
    chat.configure(state="disabled")   # vuelve a bloquear
    chat.yview(tk.END)
    

def enviar_mensaje():
    
        
    pregunta = entrada_usuario.get()

    if pregunta.strip() == "":
        return

    escribir_chat("Tú: " + pregunta + "\n", "usuario")
    respuesta = responder(pregunta)
    escribir_chat("FWD-Bot: " + respuesta + "\n\n", "bot")

    entrada_usuario.delete(0, tk.END)
    chat.yview(tk.END)

def enviar_predefinida(texto):
    entrada_usuario.delete(0, tk.END)
    entrada_usuario.insert(0, texto)
    enviar_mensaje()

# --------- Ventana principal ---------

ventana = tk.Tk()
ventana.title("FWD-Bot Educativo")
ventana.geometry("900x650")
ventana.minsize(850, 600)
ventana.configure(bg="#E8F6F3")  # Fondo suave
ventana.resizable(True, True)

# --------- Título ---------
titulo = tk.Label(ventana,
                  text="🤖 Aprende qué es un Forward",
                  font=("Comic Sans MS", 16, "bold"),
                  bg="#E8F6F3",
                  fg="#2C3E50")
titulo.pack(pady=10)

subtitulo = tk.Label(ventana,
                     text="¡Pregúntame lo que quieras!",
                     font=("Comic Sans MS", 11),
                     bg="#E8F6F3")
subtitulo.pack()

# --------- Área de chat ---------
chat = scrolledtext.ScrolledText(
    ventana,
    wrap=tk.WORD,
    font=("Arial", 11),
    bd=0,
    padx=10,
    pady=10
)
chat.configure(state="disabled") 
chat.pack(padx=15, pady=10, fill=tk.BOTH, expand=True)

# Colores de mensajes
chat.tag_config("usuario", background="#D5F5E3", spacing3=8)
chat.tag_config("bot", background="#D6EAF8", spacing3=8)

escribir_chat(
    "¡Hola! 😄 Soy FWD-Bot.\n"
    "Voy a enseñarte qué es un Forward.\n\n",
    "bot"
)

# --------- Botones de ayuda ---------
frame_botones = tk.Frame(ventana, bg="#E8F6F3")
frame_botones.pack(pady=5)

preguntas = [
    "¿Que es un forward?",
    "¿Para qué sirve?",
    "Dame un ejemplo",
    "¿Qué es cobertura?",
    "¿Por qué es importante?"
]

for p in preguntas:
    tk.Button(frame_botones,
              text=p,
              command=lambda x=p: enviar_predefinida(x),
              bg="#5DADE2",
              fg="white",
              font=("Arial", 9, "bold"),
              relief="flat",
              padx=10,
              pady=5).pack(side="left", padx=5)

# --------- Entrada de texto ---------
entrada_usuario = tk.Entry(ventana, font=("Arial", 12))
entrada_usuario.pack(padx=15, pady=10, fill=tk.X)

# --------- Botón enviar ---------
boton_enviar = tk.Button(ventana,
                         text="Enviar",
                         command=enviar_mensaje,
                         bg="#58D68D",
                         fg="white",
                         font=("Arial", 11, "bold"),
                         relief="flat",
                         pady=8)
boton_enviar.pack(pady=5)

ventana.bind('<Return>', lambda event: enviar_mensaje())

ventana.mainloop()
