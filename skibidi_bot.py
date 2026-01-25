import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def comandos(ctx):
    await ctx.send("hola esta es la lista de comandos moneda hello plastico metales maderas vidrios heh mem")

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def moneda(ctx):
    x=random.randint(1,2)
    if x == 1:
        await ctx.send("salio cara")
    elif x == 2:
        await ctx.send("salio cruz")

@bot.command()
async def plastico(ctx):
    await ctx.send(("la degradacion del plastico tarda alrededor de 500 años en plasticos duros como vasos"
    "y jarras,entre 150 y 400 años para las bolsas platicas"))

@bot.command()
async def metales(ctx):
    await ctx.send("las baterias puede llegar a tardar 1000 años para oxidarse gracias a su interior que pueden llegar a contener " \
    "litio,zinc,niquel,cadmio y Manganeso.Y los metales como las latas de acero se oxidan entre los 50 y 100 años y el aluminio tarda entre 200 y 500 años")

@bot.command()
async def maderas(ctx):
    await ctx.send("las maderas debido a ser un material natural tardan menos en degradarse," 
    "la madera sin tratar se degrada alrededor 1-3 años y la tratada tarda de 5 a 10 años")

@bot.command()
async def vidrios(ctx):
    await ctx.send("los vidrios son muy malos con el medio ambiente ya que tarda en degradarse 4000 años practicamente no se degrada nunca")

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def mem(ctx):
    y=random.choice(os.listdir('MEMES/images'))
    with open(f'MEMES/images/{y}', 'rb') as f:
        # ¡Vamos a almacenar el archivo de la biblioteca Discord convertido en esta variable!
        picture = discord.File(f)
    # A continuación, podemos enviar este archivo como parámetro.
    await ctx.send(file=picture)

bot.run("
