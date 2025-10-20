import telebot
#Importamos el QRcode desde el pyqrcode
import pyqrcode
import png
from pyqrcode import QRCode
#Importamos para el pdf
from fpdf import FPDF
import os
import pytube
import requests
import smtplib


bot=telebot.TeleBot("7859183553:AAGggRZb7jZI4UHOos5bu_af_E_RV_P2Tt8")


@bot.message_handler(commands=["start"])
def enviarbienvenida(message):
    bot.send_message(message.chat.id, "Hola Daniel en que te puedo ayudar?\nTengo solo 4 funciones que te podían ayudar:\n1:Código QR\n2:Pasar foto para hacer un pdf\n3:Descargar video youtube\n4:Enviar correo")


#Código QR
@bot.message_handler(commands=["1"]) #Con esto llamamos a la opción qr
def códigoqr(message): #Aqui generamos el mensaje que queremos que nos devuelva
    bot.reply_to(message,"Estas en la opcion del qr\n---------------------------------------------------\nDame una url para generar el correspondiente código qr")
    bot.register_next_step_handler(message, CrearQR) #Aqui es para que nos pase directamente a la otra función

def CrearQR(message):#Aqui ya es la creación del qr
    url = pyqrcode.create(message.text)
    url.png("myqr.png", scale=6)
    bot.reply_to(message, "Aqui te enviamos el código en formato png")#Aqui queremos que nos responda al mensaje diciendo en que formato nos lo va a enviar

    with open("myqr.png","rb") as archivoqr:#Aqui ya lo abrimos y ya podemos ver como seguidamente de lo anterior nos manda ya el código qr
        bot.send_document(message.chat.id,archivoqr)

#Convertir imagenes a pdf
@bot.message_handler(commands=["2"])
def Convertirimgapdf(message):
    bot.reply_to(message,"Estas en la opcion del pdf\n---------------------------------------------------\nDejanos aqui una imagen para convertirtela a pdf")
    bot.register_next_step_handler(message, Crearpdf)

def Crearpdf(message):
    if message.photo:
        file_id = message.photo[-1].file_id
        file_info=bot.get_file(file_id)
        downloaded_file = bot.download_file(file_info)

        image_paht="imagen_random.jpg"
        with open(image_paht,"wb") as archivonuevo:
            archivonuevo.write(downloaded_file)

        print("Imagen guardada y descargada como imagen_random.jpg")
    try:
        pdf=FPDF()
        pdf.add_page()
        pdf.image("imagen_random.jpg",w=100,h=190)
        pdf.output("imagen.pdf", "F")
        with open("imagen.pdf","rb") as archivopdf:
            bot.send_document(message.chat.id, archivopdf)
        os.remove(image_paht)
        os.remove(pdf.image)
    except Exception as e:
        bot.reply_to(pdf.output)

#Descargar un video de youtube ya le pasamos la url
@bot.message_handler(commands=["3"])
def descargarvideoyt(message):
    bot.reply_to(message,"Estas en la opcion de descargar el video de yt desde tu link\n---------------------------------------------------------\nDejanos aqui un link a tu video")
    bot.register_next_step_handler(message, Crearenlace)
def Crearenlace(message):
    url = message.text.strip()  # Eliminar espacios innecesarios

    try:
        # Validar URL
        if not (url.startswith("https://") or url.startswith("http://")):
            bot.reply_to(message, "Por favor, envía un enlace válido (debe comenzar por http:// o https://).")
            return

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }

        # Intentar descargar contenido
        response = requests.get(url, headers=headers, stream=True)
        if response.status_code == 200:
            archivo = "video.mp4"
            with open(archivo, "wb") as f:
                for chunk in response.iter_content(chunk_size=1024):
                    if chunk:
                        f.write(chunk)

            # Subir a file.io
            link = upload_to_fileio(archivo)
            if link:
                bot.reply_to(message, f"Tu archivo se ha subido correctamente. Puedes descargarlo desde aquí: {link}")
            else:
                bot.reply_to(message, "Hubo un error al subir el archivo.")
            os.remove(archivo)  # Eliminar archivo local
        else:
            bot.reply_to(message, f"No se pudo acceder al recurso. Error {response.status_code}.")
    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(message, "Ha ocurrido un error. Por favor, inténtalo de nuevo.")

def upload_to_fileio(archivo):
    url = "https://file.io"
    try:
        with open(archivo, "rb") as f:
            response = requests.post(url, files={"file": f})
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                return data["link"]
            else:
                print("Error al subir el archivo: Respuesta del servidor no exitosa.")
                return None
        else:
            print(f"Error al subir a file.io: {response.status_code}")
            return None
    except Exception as e:
        print(f"Error al subir archivo: {e}")
        return None
    
@bot.message_handler(commands=["4"])
def emailenviar(message):
    bot.reply_to(
        message,
        "Estás en la opción de enviar un correo\n"
        "---------------------------------------------------------\n"
        "Escribe tu mensaje para el correo."
    )
    bot.register_next_step_handler(message, enviar_correo)

def enviar_correo(message):
    # Credenciales de correo (reemplazar con variables de entorno para mayor seguridad)
    email ="danieldelosreyesruiz431@gmail.com"
    contraseña ="ypyg arek kags iuod"

    if not email or not contraseña:
        bot.reply_to(message, "Error: Las credenciales no son las correctas")
        return

    # Configuración del servidor SMTP
    try:
        con = smtplib.SMTP("smtp.gmail.com", 587)
        con.starttls()
        con.login(email, contraseña)

        # Contenido del mensaje
        destinatario = "Danieldelosreyesruiz431@gmail.com"
        asunto = "Correo desde bot de Telegram"
        mensaje = f"Subject: {asunto}\n\n{message.text}"

        # Enviar el correo
        con.sendmail(from_addr=email, to_addrs=destinatario, msg=mensaje)
        con.close()

        bot.reply_to(message, "El correo ha sido enviado exitosamente ")
    except Exception as e:
        bot.reply_to(message, f"Error al enviar el correo: {e}")
    

#incia el bot
print("Iniciando el bot")
bot.infinity_polling()