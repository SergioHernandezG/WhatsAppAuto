from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys
import time
import os

CHROMEDRIVER_PATH = r'C:\Users\Dell\Desktop\Proyectos\Python\WhatsAppAuto\chromedriver-win64\chromedriver.exe'

service = Service(CHROMEDRIVER_PATH)
driver = webdriver.Chrome(service=service)
driver.get('https://web.whatsapp.com/')
print("Escanea el código QR y espera...")

time.sleep(20)

def cerrar_popup():
    try:
        # Busca cualquier botón visible con texto común de cierre
        botones = driver.find_elements(By.XPATH, '//button')
        for boton in botones:
            texto = boton.text.strip().lower()
            if texto in ["ok", "entendido", "got it", "cerrar"]:
                boton.click()
                print("Ventana emergente cerrada.")
                time.sleep(2)
                return True
    except Exception:
        pass
    return False

respondidos_por_chat = {}

while True:
    try:
        cerrar_popup()
        # Intenta obtener mensajes y número del chat activo
        try:
            mensajes = driver.find_elements(By.XPATH, '//div[contains(@class,"message-in")]')
            numero = driver.find_element(By.XPATH, '//header//span[@dir="auto"]').text
        except Exception:
            # Si no hay chat activo, espera y sigue
            time.sleep(1)
            continue

        if mensajes:
            ultimo_mensaje = mensajes[-1]
            try:
                texto = ultimo_mensaje.find_element(By.XPATH, './/span[contains(@class,"selectable-text")]').text
                # Solo responde si el último mensaje es "hola" y no se ha respondido ese "hola"
                if texto.strip().lower() == "hola" and respondidos_por_chat.get(numero) != texto:
                    input_box = driver.find_element(By.XPATH, '//footer//div[@contenteditable="true"]')
                    input_box.send_keys("mangucho")
                    input_box.send_keys(Keys.ENTER)
                    print(f"Respondido a {numero} con 'mangucho'")
                    respondidos_por_chat[numero] = texto
                    time.sleep(1)
                # Si el último mensaje no es "hola" o ya se respondió, no hace nada
            except Exception:
                pass
        time.sleep(1)
    except Exception as e:
        print("Error general:", e)
        # No break, sigue funcionando
        time.sleep(1)

driver.quit()