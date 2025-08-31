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

menu_principal = (
    "Buen día, ¿en qué podemos ayudarle?\n"
    "Menú:\n"
    "1. Hacer recarga\n"
    "2. Catálogo de chanclas\n"
    "3. Catálogo de útiles escolares\n"
    "4. Catálogo de termos\n"
    "5. Mantenimiento\n"
    "6. Hablar con un asesor\n"
    "Por favor, seleccione el número de la opción que desea."
)

submenus = {
    "1": "Recargas disponibles:\n1. Telcel\n2. AT&T\n3. Movistar\nResponda con el número de la compañía.\n0. Regresar al menú principal",
    "2": "Catálogo de chanclas:\n- Chancla modelo A\n- Chancla modelo B\n- Chancla modelo C\n¿Desea recibir imágenes?\n0. Regresar al menú principal",
    "3": "Catálogo de útiles escolares:\n- Mochilas\n- Cuadernos\n- Lápices\n¿Desea recibir imágenes?\n0. Regresar al menú principal",
    "4": "Catálogo de termos:\n- Termo 500ml\n- Termo 1L\n¿Desea recibir imágenes?\n0. Regresar al menú principal",
    "5": "Servicios de mantenimiento:\n1. Reparación de celulares\n2. Reparación de computadoras\nResponda con el número del servicio.\n0. Regresar al menú principal",
    "6": "Un asesor se comunicará con usted en breve. Por favor, espere.\n0. Regresar al menú principal"
}

estado_chat = {}

while True:
    try:
        cerrar_popup()
        try:
            mensajes = driver.find_elements(By.XPATH, '//div[contains(@class,"message-in")]')
            numero = driver.find_element(By.XPATH, '//header//span[@dir="auto"]').text
        except Exception:
            time.sleep(1)
            continue

        if mensajes:
            ultimo_mensaje = mensajes[-1]
            try:
                texto = ultimo_mensaje.find_element(By.XPATH, './/span[contains(@class,"selectable-text")]').text.strip()
                estado = estado_chat.get(numero, "menu_principal")

                input_box = driver.find_element(By.XPATH, '//footer//div[@contenteditable="true"]')

                # Si está en el menú principal
                if estado == "menu_principal":
                    # Solo envía el menú si el usuario envió un mensaje nuevo y no es una opción válida
                    if respondidos_por_chat.get(numero) != texto and texto not in submenus:
                        input_box.send_keys(menu_principal)
                        input_box.send_keys(Keys.ENTER)
                        print(f"Menú principal enviado a {numero}")
                        respondidos_por_chat[numero] = texto
                    # Si el usuario selecciona una opción válida, muestra solo el submenú
                    if texto in submenus and respondidos_por_chat.get(numero) != texto:
                        input_box.send_keys(submenus[texto])
                        input_box.send_keys(Keys.ENTER)
                        print(f"Submenú '{texto}' enviado a {numero}")
                        estado_chat[numero] = texto
                        respondidos_por_chat[numero] = texto
                # Si está en un submenú
                elif estado in submenus:
                    # Si el usuario envía "0", regresa al menú principal
                    if texto == "0" and respondidos_por_chat.get(numero) != texto:
                        input_box.send_keys(menu_principal)
                        input_box.send_keys(Keys.ENTER)
                        print(f"Regresó al menú principal {numero}")
                        estado_chat[numero] = "menu_principal"
                        respondidos_por_chat[numero] = texto
                    # Si el usuario envía otro número, puedes agregar lógica aquí para más acciones
                    elif respondidos_por_chat.get(numero) != texto:
                        input_box.send_keys("Opción recibida. Si desea regresar al menú principal, envíe 0.")
                        input_box.send_keys(Keys.ENTER)
                        respondidos_por_chat[numero] = texto

            except Exception:
                pass
        time.sleep(1)
    except Exception as e:
        print("Error general:", e)
        time.sleep(1)

driver.quit()