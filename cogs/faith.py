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

        saints = "\n".join(
            f"~ {s}" for s in (saint.get("saints") or [])
        ) or "No saints today."

        feasts = "\n".join(
            f"~ {f}" for f in (saint.get("feasts") or [])
        ) or "No feasts today."

        fast_level = saint.get("fast_level_desc") or "No fasting information."

        fast_abs = "\n".join(
            f"~ {a.title()}" for a in (saint.get("fast_abstentions") or [])
        ) or "No abstentions."

        titles = saint.get("titles") or []
        title = "\n".join(titles) if isinstance(titles, list) else str(titles)

        tone = saint.get("tone")
        tone = str(tone) if tone is not None else "No tone."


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