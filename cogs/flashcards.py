import discord
from discord.ext import commands
from discord import app_commands
from utils.ai import ask_ai
from utils.embeds import info_embed
from utils.topics import get_topics
import config

class Flashcards(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="flashcard", description="Generate flashcards for a topic")
    @app_commands.describe(
        subject="Which subject?",
        topic="Which topic?",
        amount="How many flashcards? (default 5)"
    )
    @app_commands.choices(subject=[
        app_commands.Choice(name=s.replace("-", " ").title(), value=s) for s in config.SUBJECTS
    ])
    async def flashcard(self, interaction: discord.Interaction, subject: str, topic: str, amount: int = 5):
        await interaction.response.defer()

        if amount > 10:
            amount = 10

        prompt = f"""
        Create {amount} clear and useful GCSE flashcards for the topic "{topic}" in {subject}.
        
        Format each one like this:
        
        **Card 1**
        Q: Question here
        A: Answer here
        
        Keep the questions focused and the answers concise but complete.
        """

        cards = await ask_ai(prompt)

        embed = info_embed(
            f"Flashcards — {topic}",
            cards
        )
        await interaction.followup.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Flashcards(bot))