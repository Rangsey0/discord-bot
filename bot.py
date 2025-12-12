import os
import random
import discord
from discord.ext import commands
from dotenv import load_dotenv

# -----------------------------
# Discord Bot Configuration
# -----------------------------
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -----------------------------
# Quote List
# -----------------------------
quotes = [
    "Believe you can and you're halfway there.",
    "You miss 100% of the shots you don't take.",
    "Do something today that your future self will thank you for.",
    "Stay hungry, stay foolish.",
    "The harder you work, the luckier you get.",
    "The truth was, what caused people to lose out had nothing to do with timing, but rather, their own hesitation.",
    "Those who were seen dancing were thought to be insane by those who could not hear the music.",
    "Preoccupied with a single leaf… you won’t see the tree. Preoccupied with a single tree… you’ll miss the entire forest."
]

# -----------------------------
# Events
# -----------------------------
@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user} (ID: {bot.user.id})")
    print("Bot is up and running!")


# -----------------------------
# Commands
# -----------------------------
@bot.command()
async def quote(ctx):
    """Send a random motivational quote."""
    await ctx.send(random.choice(quotes))


@bot.command()
async def ping(ctx):
    """Check bot latency."""
    await ctx.send(f"Pong! 🏓 Latency: {round(bot.latency * 1000)}ms")


@bot.command()
async def roll(ctx, sides: int = 6):
    """Roll a dice. Default is 6 sides."""
    result = random.randint(1, sides)
    await ctx.send(f"🎲 You rolled a **{result}** out of **{sides}**!")


@bot.command()
async def userinfo(ctx, member: discord.Member = None):
    """Show information about a user."""
    member = member or ctx.author  # If no user mentioned, use command author

    embed = discord.Embed(
        title=f"User Info - {member}",
        color=discord.Color.blue()
    )
    embed.set_thumbnail(url=member.avatar.url if member.avatar else member.default_avatar.url)

    embed.add_field(name="Username", value=member.name, inline=True)
    embed.add_field(name="User ID", value=member.id, inline=True)
    embed.add_field(name="Display Name", value=member.display_name, inline=True)

    embed.add_field(
        name="Account Created",
        value=member.created_at.strftime("%Y-%m-%d %H:%M:%S"),
        inline=False
    )
    embed.add_field(
        name="Joined Server",
        value=member.joined_at.strftime("%Y-%m-%d %H:%M:%S") if member.joined_at else "Unknown",
        inline=False
    )

    roles = [role.mention for role in member.roles if role.name != "@everyone"]
    embed.add_field(
        name=f"Roles ({len(roles)})",
        value=", ".join(roles) if roles else "No Roles",
        inline=False
    )

    embed.set_footer(text=f"Requested by {ctx.author}")

    await ctx.send(embed=embed)


@bot.command()
async def serverstats(ctx):
    """Show statistics about the server."""
    guild = ctx.guild

    embed = discord.Embed(
        title=f"📊 Server Statistics — {guild.name}",
        color=discord.Color.green()
    )
    embed.set_thumbnail(url=guild.icon.url if guild.icon else None)

    # Member counts
    total_members = guild.member_count
    online_members = sum(1 for m in guild.members if m.status != discord.Status.offline)

    # Channels
    text_channels = len(guild.text_channels)
    voice_channels = len(guild.voice_channels)
    category_count = len(guild.categories)

    # Roles
    roles = len(guild.roles)

    # Server creation date
    created_at = guild.created_at.strftime("%Y-%m-%d %H:%M:%S")

    embed.add_field(name="👥 Total Members", value=total_members, inline=True)
    embed.add_field(name="🟢 Online Members", value=online_members, inline=True)
    embed.add_field(name="📝 Text Channels", value=text_channels, inline=True)
    embed.add_field(name="🔊 Voice Channels", value=voice_channels, inline=True)
    embed.add_field(name="📂 Categories", value=category_count, inline=True)
    embed.add_field(name="🎭 Roles", value=roles, inline=True)
    embed.add_field(name="📅 Created On", value=created_at, inline=False)

    embed.set_footer(text=f"Requested by {ctx.author}")

    await ctx.send(embed=embed)


# -----------------------------
# Run Bot Safely
# -----------------------------
# BOT TOKEN must be stored in an environment variable named DISCORD_TOKEN
load_dotenv()
token = os.getenv("DISCORD_TOKEN")

if not token:
    raise ValueError("❌ ERROR: DISCORD_TOKEN environment variable not set.")

bot.run(token)