import discord
from discord.ext import commands
import pyttsx3
import random
import os


engine = pyttsx3.init()


CONSEJOS = [
    "Reduce, reutiliza y recicla siempre que puedas.",
    "Usa transporte público o bicicleta para reducir emisiones.",
    "Evita el uso de plásticos de un solo uso.",
    "Ahorra agua cerrando el grifo mientras te cepillas."
]

RETOS = [
    "Hoy intenta no usar bolsas plásticas.",
    "Planta una semilla o árbol esta semana.",
    "Recoge 5 botellas o latas de la calle y recíclalas.",
    "Apaga luces que no uses en casa."
]


bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())


def hablar(texto):
    """Convierte texto a voz."""
    engine.say(texto)
    engine.runAndWait()


@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}")


@bot.command()
async def consejo(ctx):
    """Envía un consejo ambiental."""
    mensaje = random.choice(CONSEJOS)
    await ctx.send(f"♻ Consejo ambiental: {mensaje}")
    hablar(mensaje)


@bot.command()
async def reto(ctx):
    """Envía un reto ambiental."""
    mensaje = random.choice(RETOS)
    await ctx.send(f"💪 Reto ambiental: {mensaje}")
    hablar(mensaje)


@bot.command()
async def clima(ctx):
    """Clima simulado para ejemplo."""
    clima_falso = "Hoy el clima está soleado con 25°C."
    await ctx.send(f"🌤 {clima_falso}")
    hablar(clima_falso)


@bot.command()
async def imagen(ctx):
    """Envía una imagen ambiental desde carpeta local."""
    carpeta = "imagenes"
    if not os.path.exists(carpeta):
        await ctx.send("📂 Carpeta 'imagenes' no encontrada.")
        return

    archivos = os.listdir(carpeta)
    if not archivos:
        await ctx.send("📂 No hay imágenes en la carpeta.")
        return

    archivo = random.choice(archivos)
    ruta = os.path.join(carpeta, archivo)
    await ctx.send(file=discord.File(ruta))



bot.run("")
