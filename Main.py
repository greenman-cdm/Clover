import os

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

        except Exception as e:
            print(f"Error syncing commands: {e}")




intents = discord.Intents.default()
intents.message_content=True
client = Client(command_prefix="!", intents=intents)

GUILD_ID = discord.Object(id=1578455736931975290)

@client.tree.command(name="ping", description="Checks if I'm awake!", guild=GUILD_ID)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")


client.run(TOKEN)
