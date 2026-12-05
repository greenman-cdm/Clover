import json
import os
import random

import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

with open("data/kjv.json", "r", encoding="utf-8") as file:
    bible = json.load(file)

    print (bible["name"])

#Bible helpers

def normalise(text: str) -> str:
    return text.lower().replace(" ", "").replace(".", "")

BOOK_LOOKUP = {}
for b in bible["books"]:
    BOOK_LOOKUP[normalise(b["englishName"])] = b
    BOOK_LOOKUP[normalise(b["book"])] = b
BOOK_LOOKUP["psalm"] = BOOK_LOOKUP["psalms"]
BOOK_LOOKUP["songofsongs"] = BOOK_LOOKUP["songofsolomon"]
BOOK_LOOKUP["revelations"] = BOOK_LOOKUP["revelation"]

def find_book(name: str):
    return BOOK_LOOKUP.get(normalise(name))

def find_chapter(book: dict, number: int):
    for ch in book["chapters"]:
        if ch["chapter"] == number:
            return ch
    return None

def find_verse(chapter: dict, number: int):
    for v in chapter["verses"]:
        if v["number"] == number:
            return v
    return None

def pick_random_verse(book: dict | None = None):
    """Returns (book, chapter, verse). Uses the whole Bible if no book is given."""
    if book is None:
        book = random.choice(bible["books"])
    chapter = random.choice(book["chapters"])
    verse = random.choice(chapter["verses"])
    return book, chapter, verse

def verse_embed(interaction: discord.Interaction, book: dict, chapter: dict, verse: dict):
    embed = discord.Embed(
        title=f"\U0001F4D6 {book['englishName']} {chapter['chapter']}:{verse['number']}",
        description=verse["text"],
        color=discord.Color.green()
    )
    embed.set_thumbnail(url=interaction.client.user.display_avatar.url)
    embed.set_footer(text="\U0001F33F Clover ~ v0.0.1\nHope you enjoy \U0001F49A")
    return embed

async def send_error(interaction: discord.Interaction, message: str):
    await interaction.response.send_message(message, ephemeral=True)

POPULAR_BOOKS = [
    "Genesis", "Exodus", "Deuteronomy", "Joshua", "1 Samuel", "Job", "Psalms",
    "Proverbs", "Ecclesiastes", "Isaiah", "Jeremiah", "Daniel",
    "Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians",
    "Galatians", "Ephesians", "Philippians", "Hebrews", "James", "Revelation"
]

async def book_autocomplete(interaction: discord.Interaction, current: str):
    current = current.lower().strip()

    # Nothing typed yet: show a mix of Old and New Testament books
    if not current:
        names = POPULAR_BOOKS
    else:
        all_names = [b["englishName"] for b in bible["books"]]
        starts = [n for n in all_names if n.lower().startswith(current)]
        contains = [n for n in all_names if current in n.lower() and n not in starts]
        names = (starts + contains)[:25]

    return [app_commands.Choice(name=name, value=name) for name in names]

bot = commands.Bot(command_prefix="!", intents=intents)

# Commands

@bot.event
async def on_ready():
    synced = await bot.tree.sync()
    print(f"Synced {len(synced)} commands")
    print(f"Logged in as {bot.user}")

@bot.tree.command(name="ping", description="To check if the bot is online")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")

@bot.tree.command(name="coinflip", description="Flips a coin")
async def coinflip(interaction: discord.Interaction):
    flipped_side = random.choice(["Heads", "Tails"])
    await interaction.response.send_message(flipped_side)

@bot.tree.command(name="say", description="Make Clover say something")
async def say(
    interaction: discord.Interaction,
    message: str,
    user: discord.User | None = None
):
    if user:
        await interaction.response.send_message(
            f"{user.mention} {message}",
            allowed_mentions=discord.AllowedMentions(users=True, everyone=False, roles=False)
        )
    else:
        await interaction.response.send_message(
            message,
            allowed_mentions=discord.AllowedMentions.none()
        )

@bot.tree.command(name="help", description="Shows all commands.")
async def help_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Hi, I'm Clover!",
        description="My goal is to help Christian communities, and be the best companion ever!",
        colour=discord.Color.green()
    )

    embed.set_thumbnail(
        url=interaction.client.user.display_avatar.url
    )
    embed.add_field(
        name="Utilities:",
        value="/help - Shows this menu.\n/about - Info about me.\n/ping - Checks whether I'm online.\n/say - Makes me say something.\n/credits - Who made Clover",
        inline=False
    )
    embed.add_field(
        name="Bible:",
        value="/randomverse - Random verse from the whole Bible.\n/verse - Look up a specific verse.\n/book - Random verse from a specific book.",
        inline=False
    )
    embed.add_field(
        name="Prayer:",
        value="Coming soon.",
        inline=False
    )
    embed.add_field(
        name="Faith:",
        value="Coming soon.",
        inline=False
    )
    embed.add_field(
        name="Games:",
        value="/coinflip - Flips a coin.\nMore coming soon.",
        inline=False
    )
    embed.add_field(
        name="Moderation:",
        value="Coming soon.",
        inline=False
    )
    embed.set_footer(
        text="🌿  Clover ~ v0.0.1\nHope you enjoy 💚"
    )

    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="about", description="Provides info on Clover.")
async def about(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Welcome to About!",
        description="This is where you'll find a ton of info about me.",
        colour = discord.Color.green()
    )

    embed.set_thumbnail(
        url=interaction.client.user.display_avatar.url
    )
    embed.add_field(
        name="Bot version:",
        value="0.0.1",
        inline=False
    )
    embed.add_field(
        name="Owner:",
        value="Harry/Greenman5555",
        inline=False
    )
    embed.set_footer(
        text="Thats all for now!"
    )

    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="credits", description="Who made Clover.")
async def credits(interaction: discord.Interaction):
    embed = discord.Embed(
        title="Credits.",
        colour=discord.Color.green()
    )
    embed.add_field(
        name="Developers:",
        value="Greenman~Founder and lead developer",
        inline=False
    )
    embed.add_field(
        name="Bible:",
        value="Midvash bible data\n Kjv~Public domain",
        inline=False
    )
    embed.add_field(
        name="Framework:",
        value="discord.py"
    )



@bot.tree.command(name="randomverse", description="Shows a random verse from the whole Bible.")
async def randomverse(interaction: discord.Interaction):
    book, chapter, verse = pick_random_verse()
    await interaction.response.send_message(embed=verse_embed(interaction, book, chapter, verse))

@bot.tree.command(name="verse", description="Looks up a specific Bible verse.")
@app_commands.describe(
    book="The book of the Bible (e.g. John)",
    chapter="The chapter number",
    verse="The verse number"
)
@app_commands.autocomplete(book=book_autocomplete)
async def verse_command(
    interaction: discord.Interaction,
    book: str,
    chapter: app_commands.Range[int, 1, 150],
    verse: app_commands.Range[int, 1, 176]
):
    chosen_book = find_book(book)
    if chosen_book is None:
        await send_error(interaction, f"I couldn't find a book called **{book}**. Try the autocomplete list!")
        return

    chosen_chapter = find_chapter(chosen_book, chapter)
    if chosen_chapter is None:
        total = len(chosen_book["chapters"])
        await send_error(
            interaction,
            f"**{chosen_book['englishName']}** only has {total} chapter{'s' if total != 1 else ''}."
        )
        return

    chosen_verse = find_verse(chosen_chapter, verse)
    if chosen_verse is None:
        total = len(chosen_chapter["verses"])
        await send_error(
            interaction,
            f"**{chosen_book['englishName']} {chapter}** only has {total} verse{'s' if total != 1 else ''}."
        )
        return

    await interaction.response.send_message(
        embed=verse_embed(interaction, chosen_book, chosen_chapter, chosen_verse)
    )

@bot.tree.command(name="book", description="Shows a random verse from a specific book of the Bible.")
@app_commands.describe(book="The book of the Bible (e.g. Psalms)")
@app_commands.autocomplete(book=book_autocomplete)
async def book_command(interaction: discord.Interaction, book: str):
    chosen_book = find_book(book)
    if chosen_book is None:
        await send_error(interaction, f"I couldn't find a book called **{book}**. Try the autocomplete list!")
        return

    chosen_book, chapter, verse = pick_random_verse(chosen_book)
    await interaction.response.send_message(embed=verse_embed(interaction, chosen_book, chapter, verse))

bot.run(TOKEN)
