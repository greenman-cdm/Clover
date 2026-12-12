import asyncio
import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

MY_GUILD = discord.Object(id=1578455736931975290) 

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}!")


async def setup_hook():
    await bot.load_extension("cogs.games")
    await bot.load_extension("cogs.utilities")
    await bot.load_extension("cogs.faith")
    await bot.load_extension("cogs.bible")

    bot.tree.copy_global_to(guild=MY_GUILD)
    await bot.tree.sync(guild=MY_GUILD)


bot.setup_hook = setup_hook


async def main():
    async with bot:
        await bot.start(TOKEN)


asyncio.run(main())
