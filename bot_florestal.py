import discord
from discord.ext import commands
import random

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='#', intents=intents)


@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')
    await bot.change_presence(activity=discord.Game(name="#ajuda para comandos"))


@bot.command()
async def ola(ctx):
    await ctx.send("Olá! Sou um bot que ajuda pessoas a proteger o meio ambiente!")

@bot.command()
async def lixo(ctx):
    lixo = """
        Cor azul: Papel e Papelão, como jornais
        Cor vermelha: Plástico, como garrafas
        Cor amarela: Metais, como tampas de garrafas
        Cor verde: Vidro, como vasos de vidro
        """
    await ctx.send(lixo)


@bot.command()
async def dicas(ctx):
    dicas = [
        "Jogue o lixo no lixo!",
        "Sempre descarte o lixo no lugar certo!",
        "Utilize meios de transportes que não poluem!",
        "Plante vegetais e árvores!",
        "Reduza o consumo de plástico!",
        "Reutilize o lixo, ele sempre pode virar algo bonito!",
        "Não desperdice água!!"
    ]
    dica = random.choice(dicas)
    await ctx.send(dica)

@bot.command()
async def reciclar(ctx, item):
    item = item.lower()
    if item == "papel" or item == "papelão":
        resposta = "O papel deve ser reciclado na lixeira azul."
    elif item == "plástico":
        resposta = "O plástico deve ser reciclado na lixeira vermelha."
    elif item == "metal":
        resposta = "O metal deve ser reciclado na lixeira amarela."
    elif item == "vidro":
        resposta = "O vidro deve ser reciclado na lixeira verde."
    else:
        resposta = "Desculpe, não tenho informações sobre esse item."
    await ctx.send(resposta)


@bot.command()
async def decompositar(ctx, item):
    if item == "papel":
        resposta = "O papel demora de 2 a 6 semanas para ele se decompor!"
    elif item == "plástico":
        resposta = " Ele é um material que demora demais! Ele pode demorar de 20 ou 600 anos para se decompor!"
    elif item == "metal":
        resposta = "Ele é igual o plástico, demora muito! Pode levar de 100 a 500 anos para se decompor!"
    elif item == "vidro":
        resposta = "O vidro é o material que mais demora para se decompor! Ele pode levar até 1 milhão de anos!"
    else:
        resposta = "Você deve falar se é metal, vidro, plástico ou papel!"

    await ctx.send(resposta)
@bot.command()
async def ajuda(ctx):
    ajuda = """
    Quais são os meus comandos???
    #ola - Me apresento!
    #lixo - Informo as cores e o que deve ser jogado em cada lixeira!
    #dicas - Dou dicas aleatórias para ajudar o meio ambiente!
    #reciclar <item> - Informo em qual lixeira deve ser jogado o item! Você deve informar se ele é papel, plástico, metal ou vidro!
    #decompositar <item> - Informo o tempo que o item leva para se decompor! Você deve informar se ele é papel, plástico, metal ou vidro!
    """
    await ctx.send(ajuda)




bot.run("SEU TOKEN AQUI!!!!!")
