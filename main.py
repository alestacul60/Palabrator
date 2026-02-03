import pywhatkit
import pyautogui
import time
import webbrowser
from datetime import datetime

telefono = "+54 9 3482 746427"
repeticiones = 5

palabras = []
delay_entre_palabras = 0.3
delay_entre_ciclos = 0.1

def cargar_mensaje_desde_txt():
    """Carga el mensaje desde un archivo de texto"""
    try:
        with open('mensaje.txt', 'r', encoding='utf-8') as archivo:
            mensaje = archivo.read().strip()
        return mensaje
    except FileNotFoundError:
        print("❌ Error: No se encontró el archivo 'mensaje.txt'")
        print("💡 Creando archivo de ejemplo...")
    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")

def abrir_whatsapp_web():
    numero_limpio = telefono.replace(" ", "").replace("+", "").replace("-", "")
    
    url = f"https://web.whatsapp.com/send?phone={numero_limpio}"
    webbrowser.open(url)
    
    print("🌐 Abriendo WhatsApp Web...")
    time.sleep(10)
    pyautogui.press('enter')
    time.sleep(2)

def enviar_mensaje(texto):
    pyautogui.write(texto)
    pyautogui.press('enter')
    time.sleep(1)

print("📱 Iniciando envío automático de mensajes...")

mensaje = cargar_mensaje_desde_txt()
print(f"📄 Mensaje cargado desde archivo: '{mensaje}'")

palabras = mensaje.split() # type: ignore
print(f"📊 Total de palabras a enviar: {len(palabras)}")

abrir_whatsapp_web()

for ciclo in range(1, repeticiones + 1):
    print(f"\n🔁 Ciclo {ciclo}/{repeticiones}")
    
    for i, palabra in enumerate(palabras):
        try:
            enviar_mensaje(palabra)
            print(f"✔ Enviado: '{palabra}' ({i+1}/{len(palabras)})")
            
            if i < len(palabras) - 1:
                time.sleep(delay_entre_palabras)
                
        except Exception as e:
            print(f"❌ Error con '{palabra}': {e}")
            time.sleep(5)
    
    if ciclo < repeticiones:
        print(f"⏸ Pausa de {delay_entre_ciclos} segundos antes del próximo ciclo...")
        time.sleep(delay_entre_ciclos)

print("\n✅ Proceso terminado")