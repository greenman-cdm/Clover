import json
import random

import discord
from discord import app_commands
from discord.ext import commands

with open("data/kjv (1).json", "r", encoding="utf-8")as file:
    bible_data=json.load(file)


class bible(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="random_verse", description="Gets a random bible verse")
    async def randverse(self, interaction: discord.Interaction):
        book = random.choice(bible_data["books"])
        chapter = random.choice(book["chapters"])
        verse = random.choice(chapter["verses"])

        embed=discord.Embed(
            title=f"{book["englishName"]} {chapter["chapter"]} {verse["number"]}:",
            description=verse["text"],
            color=discord.Color.green()
        )

        await interaction.response.send_message(embed=embed)


async def setup(bot):
    await bot.add_cog(bible(bot))


