import random

import discord
from discord import app_commands
from discord.ext import commands


class Games(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="coinflip",
        description="Flips a coin"
    )
    async def coinflip(
        self,
        interaction: discord.Interaction,
        choice: str
    ):
        choice = choice.lower()
        comp_choice = random.choice(["heads", "tails"])

        if choice not in ("heads", "tails"):
            await interaction.response.send_message(
                "Please choose heads or tails.",
                ephemeral=True
            )
            return

        if choice == comp_choice:
            embed = discord.Embed(
                title="You Won!!!!",
                description=f"The coin landed on {comp_choice}.",
                color=discord.Color.green()
            )

            if choice == "heads":
                file = discord.File("Assets/Heads.png", filename="Heads.png")
                embed.set_image(url="attachment://Heads.png")
            else:
                file = discord.File("Assets/Tails.png", filename="Tails.png")
                embed.set_image(url="attachment://Tails.png")

            await interaction.response.send_message(embed=embed, file=file)

        else:
            embed = discord.Embed(
                title="You lost :(",
                description=f"The coin landed on {comp_choice}.",
                color=discord.Color.red()
            )

            if choice == "heads":
                file = discord.File("Assets/Tails.png", filename="Tails.png")
                embed.set_image(url="attachment://Tails.png")
            else:
                file = discord.File("Assets/Heads.png", filename="Heads.png")
                embed.set_image(url="attachment://Heads.png")

            await interaction.response.send_message(embed=embed, file=file)

    

async def setup(bot):
    await bot.add_cog(Games(bot))
