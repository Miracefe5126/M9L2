import discord
from discord.ext import commands
import requests
import pyttsx3
engine = pyttsx3.init()

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"{bot.user}olarak giriş yaptık")

@bot.command()
async def ping(ctx):
      await ctx.send('Merhaba! Ben {bot.user}, bir Discord hava durumu botuyum')

@bot.command()
async def weather(ctx, city):
    url = f"https://wttr.in/{city}?format=4"
    response = requests.get(url)

    if response.status_code == 200:
        await ctx.send(response.text)
        engine.save_to_file(response.text, "test.mp3")
        engine.runAndWait
        with open("test.mp3", "rb") as s:
            sound = discord.File(s)
            await ctx.send(file = sound)
    else:
        await ctx.send("Bir sorun oluştu, yeniden deneyin!")



bot.run('MTQ1MjcwMzEzNzEyMTk2NDIyNg.GRfqQY.0dTuLWKXo5HaWJMCsp6n5v8IVk_UzIwrB8lr8U')