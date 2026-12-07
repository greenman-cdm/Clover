import os
import random

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

class Client(commands.Bot):
    async def on_ready(self):
        print(f"Logged in as {self.user}!")

        try:
            guild = discord.Object(id=1578455736931975290)
            synced = await self.tree.sync(guild=guild)
            print(f"Synced {len(synced)} commands!")

        except Exception as e:  # noqa: BLE001
            print(f"Error syncing commands: {e}")




intents = discord.Intents.default()
intents.message_content=True
client = Client(command_prefix="!", intents=intents)

GUILD_ID = discord.Object(id=1578455736931975290)

@client.tree.command(name="ping", description="Checks if I'm awake!", guild=GUILD_ID)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")

@client.tree.command(name="say", description="Make me say something!", guild=GUILD_ID)
async def say(interaction: discord.Interaction, say: str):
    await interaction.response.send_message(say)
    print(f"Someone has made clover say: '{say}'!")


@client.tree.command(name="coinflip", description="Flips a coin", guild=GUILD_ID)
async def coinflip(interaction: discord.Interaction, choice: str):
    choice = choice.lower()
    comp_choice = random.choice(["heads", "tails"])

    if choice not in ("heads", "tails"):
        await interaction.response.send_message("Please choose heads or tails.", ephemeral=True)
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
            title="You lost :( ",
            description=f"The coin flipped to {comp_choice}.",
            color=discord.Color.red()
        )
        if choice == "heads":
            file = discord.File("Assets/Tails.png", filename="Tails.png")
            embed.set_image(url="attachment://Tails.png")
        else:
            file = discord.File("Assets/Heads.png", filename="Heads.png")
            embed.set_image(url="attachment://Heads.png")
        await interaction.response.send_message(embed=embed, file=file)



client.run(TOKEN)
