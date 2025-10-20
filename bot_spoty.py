import requests  # Importa la librería para realizar peticiones HTTP a la API de Spotify
import telebot  # Importa la librería para interactuar con el bot de Telegram
import os  # Importa la librería para manejar archivos y rutas del sistema operativo
import yt_dlp  # Librería para descargar videos y audios de YouTube
from telebot.types import ReplyKeyboardMarkup, KeyboardButton  # Para crear teclados personalizados en Telegram
import zipfile  # Para crear y manejar archivos ZIP

#Configuración del bot con tu token
BOT_TOKEN = "7551376456:AAE989WSZTr2no8IYMQQZK1ISU7I7IU_ejE"  # Token del bot de Telegram
bot = telebot.TeleBot(BOT_TOKEN)  # Inicializa el bot con el token

#Credenciales de Spotify
CLIENT_ID = 'b8beca9754f4427db8329c3415fb0916'  # Tu CLIENT_ID de Spotify
CLIENT_SECRET = 'bfbbc3b20f2340c4940ef3f313a026dc'  # Tu CLIENT_SECRET de Spotify

#Función para obtener el token de acceso a Spotify
def obtener_token():
    response = requests.post(
        'https://accounts.spotify.com/api/token',  # URL de autenticación de Spotify
        data={'grant_type': 'client_credentials', 'client_id': CLIENT_ID, 'client_secret': CLIENT_SECRET}
    )
    return response.json().get("access_token", None)  # Devuelve el token de acceso

#Se obtiene el token de acceso y se configura la cabecera para futuras peticiones a Spotify
access_token = obtener_token()
headers = {'Authorization': f'Bearer {access_token}', 'Accept': 'application/json', 'Content-Type': 'application/json'}

#ID del usuario autorizado para usar el bot (cambia esto con tu ID)
USUARIO_AUTORIZADO = 7097730800  

def es_usuario_autorizado(message):
    return message.chat.id == USUARIO_AUTORIZADO  # Verifica si el usuario es el autorizado

#Función para obtener información de una canción o playlist desde Spotify
def peticion_spotify(spotify_url):
    if "playlist" in spotify_url:  # Si la URL es de una playlist
        playlist_id = spotify_url.split("playlist/")[1].split("?")[0]  # Extrae el ID de la playlist
        url = f"https://api.spotify.com/v1/playlists/{playlist_id}/tracks"
        respuesta = requests.get(url, headers=headers)
        if respuesta.status_code == 200:  # Si la petición es exitosa
            datos = respuesta.json()
            return [(item['track']['name'], item['track']['artists'][0]['name']) for item in datos['items']]  # Devuelve lista de canciones
    else:  # Si es una canción individual
        track_id = spotify_url.split("track/")[1].split("?")[0]
        url = f"https://api.spotify.com/v1/tracks/{track_id}"
        respuesta = requests.get(url, headers=headers)
        if respuesta.status_code == 200:
            datos = respuesta.json()
            return [(datos["name"], datos["artists"][0]["name"])]  # Devuelve título y artista
    return None  # Si no se encontró información

#Función para descargar una canción o video de YouTube
def descargar_media(nombre_cancion, nombre_archivo, formato):
    opciones = {
        'format': 'bestvideo[height<=720]+bestaudio/best' if formato == 'mp4' else 'bestaudio/best',
        'outtmpl': f'{nombre_archivo}.%(ext)s',  # Define el nombre del archivo de salida
        'ffmpeg_location': "C:/ffmpeg-2025-02-26-git-99e2af4e78-full_build/bin/ffmpeg.exe",  # Ruta a ffmpeg
        'merge_output_format': 'mp4' if formato == 'mp4' else 'mp3',  # Define el formato de salida
        'cookies_file': 'cookies.txt',  # Usa cookies para videos con restricción de edad
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }] if formato == 'mp3' else []  # Si es MP3, extrae solo el audio
    }
    with yt_dlp.YoutubeDL(opciones) as ydl:
        info = ydl.extract_info(f"ytsearch:{nombre_cancion}", download=True)  # Busca y descarga el contenido
        if 'entries' in info and len(info['entries']) > 0:
            return f"{nombre_archivo}.{formato}"  # Devuelve el nombre del archivo descargado
    return None  # Si no se pudo descargar

#Función para crear un archivo ZIP con varias canciones
def crear_zip(canciones, nombre_zip):
    with zipfile.ZipFile(nombre_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for archivo in canciones:
            zipf.write(archivo, os.path.basename(archivo))  # Añade cada archivo al ZIP
    return nombre_zip  # Devuelve el nombre del ZIP

#Variable para almacenar el formato de descarga (MP3 o MP4)
formato_descarga = "mp3"

def set_format(format_choice):
    global formato_descarga
    formato_descarga = "mp3" if format_choice == "MP3" else "mp4"

#Comando /start: Configura el teclado con opciones
@bot.message_handler(commands=["start"])
def start(message):
    if not es_usuario_autorizado(message):
        bot.reply_to(message, "No tienes permiso para usar este bot.")
        return
    teclado = ReplyKeyboardMarkup(resize_keyboard=True)
    teclado.add(KeyboardButton("MP3"), KeyboardButton("MP4"), KeyboardButton("Playlist"))
    bot.reply_to(message, "Selecciona el formato de descarga:", reply_markup=teclado)

#Maneja la selección del usuario (MP3, MP4 o Playlist)
@bot.message_handler(func=lambda message: message.text in ["MP3", "MP4", "Playlist"])
def configurar_formato(message):
    if message.text == "Playlist":
        set_format("MP3")  # Forzamos el formato MP3 cuando se elige Playlist
        bot.reply_to(message, "Formato configurado como MP3. Ahora envía el link de Spotify.")
    else:
        set_format(message.text)  # Cambia el formato según la opción seleccionada
        bot.reply_to(message, f"Formato configurado como {formato_descarga.upper()}. Ahora envía el link de Spotify.")

#Procesa la URL de Spotify
# Función para manejar la descarga de una playlist en formato MP3 o MP4
@bot.message_handler(func=lambda message: "spotify.com" in message.text)
def procesar_url(message):
    # Obtener las canciones de la playlist de Spotify
    canciones = peticion_spotify(message.text.strip())  
    if canciones:
        archivos_descargados = []
        
        for titulo, artista in canciones:
            bot.reply_to(message, f"Descargando: {titulo} - {artista}...")
            nombre_archivo = f"{titulo} {artista}".replace(" ", "_")
            # Verifica el formato de descarga y descarga según la opción seleccionada
            archivo = descargar_media(f"{titulo} {artista}", nombre_archivo, formato_descarga)
            
            if archivo and os.path.exists(archivo):
                if formato_descarga == "mp3":
                    with open(archivo, "rb") as f:
                        bot.send_audio(message.chat.id, f, title=titulo, performer=artista)  # Envía el audio
                elif formato_descarga == "mp4":
                    with open(archivo, "rb") as f:
                        bot.send_video(message.chat.id, f)  # Envía el video
                archivos_descargados.append(archivo)
            else:
                bot.reply_to(message, f"No se pudo descargar: {titulo} - {artista}.")

        if archivos_descargados:
            if formato_descarga == "mp3" and len(canciones) > 1:
                # Solo crea el archivo ZIP si es una playlist (más de una canción)
                archivo_zip = crear_zip(archivos_descargados, "playlist.zip")
                with open(archivo_zip, "rb") as f:
                    bot.send_document(message.chat.id, f)  # Envía el archivo ZIP
                # Eliminar los archivos descargados y el ZIP
                for archivo in archivos_descargados:
                    os.remove(archivo)
                os.remove(archivo_zip)
    else:
        bot.reply_to(message, "El link de Spotify no es válido.")

if __name__ == "__main__":
    print("Iniciando el bot...")
    bot.polling(none_stop=True)  # Mantiene el bot en ejecución
