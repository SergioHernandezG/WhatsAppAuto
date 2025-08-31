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
        cerrar_popup()  # Intenta cerrar el popup antes de buscar chats
        chats = driver.find_elements(By.XPATH, '//div[@role="row"]')
        for i in range(len(chats)):
            cerrar_popup()  # Intenta cerrar el popup antes de cada click
            chats = driver.find_elements(By.XPATH, '//div[@role="row"]')  # Refresca la lista de chats
            try:
                chats[i].click()
                time.sleep(3)
                mensajes = driver.find_elements(By.XPATH, '//div[contains(@class,"message-in")]')
                numero = driver.find_element(By.XPATH, '//header//span[@dir="auto"]').text
                ult_hola = None
                for mensaje in mensajes[::-1]:
                    try:
                        texto = mensaje.find_element(By.XPATH, './/span[contains(@class,"selectable-text")]').text
                        if texto.strip().lower() == "hola":
                            ult_hola = texto
                            break
                    except Exception:
                        continue
                if ult_hola and respondidos_por_chat.get(numero) != ult_hola:
                    input_box = driver.find_element(By.XPATH, '//footer//div[@contenteditable="true"]')
                    input_box.send_keys("mangucho")
                    input_box.send_keys(Keys.ENTER)
                    print(f"Respondido a {numero} con 'mangucho'")
                    respondidos_por_chat[numero] = ult_hola
                    time.sleep(1)
            except Exception as e:
                print("Error chat:", e)
        time.sleep(10)
    except Exception as e:
        print("Error general:", e)
        break

driver.quit()