import discord
from discord import app_commands
from discord.ext import commands


class utility(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="ping",
        description="Checks if I am online"
    )
    async def ping(self, interaction: discord.Interaction):
        await interaction.response.send_message("Pong!")

    @app_commands.command(
        name="say",
        description="Make me say something"
    )
    async def say(self, interaction: discord.Interaction, say: str):
        await interaction.response.send_message(say)

    @app_commands.command(
        name="help",
        description="All my commands"
    )
    async def helpme(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="Welcome to Clover!",
            description="The bot thats designed to be an all-in-one Christian Helper on discord!",
            color=discord.Color.dark_green()
        )
        embed.set_thumbnail(url=interaction.client.user.display_avatar.url)
        embed.add_field(
            name="Utility:",
            value="/help: Shows this menu\n/credits: Everything that came into making me!\n/ping: Checks if i'm online\n/say: Makes me say something\nMore coming soon!",
            inline=False
        )
        embed.add_field(
            name="Games:",
            value="/coinflip: Flips a coin\nMore coming soon!",
            inline=False
        )
        embed.add_field(
            name="Faith:",
            value="/saint: Daily Saint\n/today: Today's important inf for the calendar\nMore coming soon",
            inline=False
        )
        embed.add_field(
            name="Bible:",
            value="Coming soon!",
            inline="False"
        )
        embed.add_field(
            name="Server help:",
            value="Coming soon!",
            inline=False
        )
        embed.set_footer(
            text="🌿 Clover ~Version 0.02"
        )
        await interaction.response.send_message(embed=embed)

    @app_commands.command(
        name="credits",
        description="Everyone who helped make me"
    )
    async def credits(self, interaction: discord.Interaction):
        embed = discord.Embed(title="Credits", description="I wouldn't be alive without these people!")
        embed.set_thumbnail(url=interaction.client.user.display_avatar.url)
        embed.add_field(
            name="Developers:",
            value="Greenman ~Lead developer and founder",
            inline=False
        )
        embed.add_field(
            name="Special thanks and other credits:",
            value="Midvash bible data ~For the bible ui\northocal for the calendar gui",
            inline=False
        )
        await interaction.response.send_message(embed=embed)
async def setup(bot):
    await bot.add_cog(utility(bot))