import discord
from datetime import datetime

def success_embed(title: str, description: str = None) -> discord.Embed:
    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.green(),
        timestamp=datetime.utcnow()
    )
    return embed

def error_embed(title: str, description: str = None) -> discord.Embed:
    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.red(),
        timestamp=datetime.utcnow()
    )
    return embed

def info_embed(title: str, description: str = None) -> discord.Embed:
    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.blurple(),
        timestamp=datetime.utcnow()
    )
    return embed

def warning_embed(title: str, description: str = None) -> discord.Embed:
    embed = discord.Embed(
        title=title,
        description=description,
        color=discord.Color.orange(),
        timestamp=datetime.utcnow()
    )
    return embed