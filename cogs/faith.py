import re

import aiohttp
import discord
from discord import app_commands
from discord.ext import commands


class faith(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="saint", description="Gives the daily saint.")
    async def saint(self, interaction: discord.Interaction):

        async with aiohttp.ClientSession() as session, session.get("https://orthocal.info/api/slavic/gregorian/") as response:
            saint = await response.json()
        

        title = saint["stories"][0]["title"]
        story = re.sub(r"<.*?>", "", saint["stories"][0]["story"])
        if len(story)> 4096:
            story = story[:4093] + "..."
        others = "\n".join(f"~ {s}" for s in saint["saints"][1:])


        embed = discord.Embed(
            title=title,
            description= story,
            color=discord.Color.green()

        )
        if others:
            embed.add_field(
                name="Also celebrated today",
                value=others,
                inline=False
            )
        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="today", description="Shows basic info for the orthodox calendar.")
    async def today(self, interaction: discord.Interaction):
        async with aiohttp.ClientSession() as session, session.get("https://orthocal.info/api/slavic/gregorian/") as response:
            saint = await response.json()

        saints="\n".join(f"~ {s}" for s in saint["saints"][0:])
        feasts="\n".join(f"~ {f}" for f in saint["feasts"][0:])
        fast_level = saint["fast_level_desc"]
        fast_abs = "\n".join(f"~ {a.title()}" for a in saint["fast_abstentions"])
        title= "\n".join(saint["titles"])
        tone= saint["tone"]


        embed = discord.Embed(
            title="Good morning.",
            description=(f"Today is the {title}"),
            color=discord.Color.green()
        )
        embed.add_field(
            name="Todays saints:",
            value=saints
        )
        embed.add_field(
            name="Todays feasts:",
            value=feasts
        )
        embed.add_field(
            name="Fasting rules:",
            value=f"{fast_level}\n\n{fast_abs}"
        )
        embed.add_field(
            name="Tone:",
            value=tone
        )
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(faith(bot))