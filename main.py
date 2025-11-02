import discord
from discord.ext import commands
from chat import Chat
import math
import dotenv
from discord import HTTPException
import os

dotenv.load_dotenv()

bot = commands.Bot("/", intents=discord.Intents.all())
chatAI: dict[str, Chat] = {}
api_key: str = os.getenv("api_discord")
max_cha_size = 2000

def checking(idKey) -> Chat:
    chat = chatAI.get(idKey)
    if chat:
        return chat
    else:
        return creatChat(idKey)

def creatChat(idKey) -> Chat:
    chatAI[idKey] = Chat()
    return chatAI[idKey]


def formatMessagem(messagem) -> list[str]:
    messagem_size = len(messagem)
    newStr = []
    loops: int = math.ceil(messagem_size / max_cha_size)
    start_Str = 0
    for i in range(1, loops + 1, 1):
        max_size_ajust = max_cha_size * i
        newStr.append(messagem[start_Str:max_size_ajust])
        start_Str = max_size_ajust
    return newStr    


@bot.command()
async def chat(ctx: commands.context.Context, *, text):
    chat = checking(ctx.channel.id)
    messagem = chat.message(input=text, user_id=str(ctx.author.id), user_name=ctx.author.name)

    try:
        await ctx.reply(messagem)
        print(chat.getMessagemView())
    except Exception:
        for string in formatMessagem(messagem):
            await ctx.reply(string)
            
        print(chat.getMessagemView())


@bot.tree.command(name="chatbot", description="converse com a ia")
@discord.app_commands.describe()
async def chatbot(ctx: discord.interactions.Interaction, *, text: str):
    chat = checking(ctx.channel_id, )
    messagem = chat.message(input=text, 
                            user_id=str(discord.interactions.
                                        InteractionMessage.author.id), 
                            user_name=discord.interactions.
                            InteractionMessage.author.name),

    try:
        await ctx.followup.send(messagem)
        print(chat.getMessagemView())
    except Exception:
        for string in formatMessagem(messagem):
            await ctx.followup.send(messagem)
            
        print(chat.getMessagemView())

    


bot.run(api_key)