import discord
from discord.ext import commands
from discord import app_commands
from utils.ai import ask_ai
from utils.data import load_user
from utils.embeds import info_embed
import config
from datetime import datetime, timedelta

class Timetable(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="timetable", description="Generate an adaptive revision timetable")
    @app_commands.describe(
        days="How many days should the plan cover? (default 7)"
    )
    async def timetable(self, interaction: discord.Interaction, days: int = 7):
        await interaction.response.defer()

        user_data = load_user(interaction.user.id)
        weak_topics = user_data.get("weak_topics", [])
        priority_subjects = [s for s, p in sorted(config.PRIORITY.items(), key=lambda x: x[1], reverse=True)]

        prompt = f"""
        Create a realistic {days}-day GCSE revision timetable for a Year 11 student.
        
        Priority subjects (highest first): {', '.join(priority_subjects)}
        Current weak topics: {', '.join(weak_topics) if weak_topics else 'None recorded yet'}
        
        Rules:
        - Keep sessions short (25-45 minutes)
        - Include breaks
        - Focus more time on weak topics and high priority subjects
        - Make sure it is realistic for someone who struggles with routine
        - Include a mix of explaining, practising, and reviewing
        - End with a short daily reflection
        
        Format it clearly day by day.
        """

        plan = await ask_ai(prompt)

        embed = info_embed(
            f"{days}-Day Adaptive Revision Timetable",
            plan
        )
        await interaction.followup.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Timetable(bot))