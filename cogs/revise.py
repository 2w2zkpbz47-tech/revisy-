import discord
from discord.ext import commands
from discord import app_commands
from utils.ai import ask_ai
from utils.embeds import info_embed, error_embed
from utils.topics import get_topics
import config

class Revise(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="revise", description="Get a clear explanation of a topic")
    @app_commands.describe(
        subject="Which subject?",
        topic="What topic do you want explained?"
    )
    @app_commands.choices(subject=[
        app_commands.Choice(name=s.replace("-", " ").title(), value=s) for s in config.SUBJECTS
    ])
    async def revise(self, interaction: discord.Interaction, subject: str, topic: str):
        await interaction.response.defer()

        prompt = f"""
        Explain the GCSE topic "{topic}" from the subject "{subject}" clearly and step-by-step.
        The student learns best when things are shown to them.
        Use simple language, clear structure, and examples.
        At the end, give 2 short questions to check understanding.
        """

        explanation = await ask_ai(prompt)

        embed = info_embed(
            f"{subject.replace('-', ' ').title()} — {topic}",
            explanation
        )
        await interaction.followup.send(embed=embed)

    @app_commands.command(name="explain", description="Ask the AI to explain anything step-by-step")
    @app_commands.describe(question="What do you want explained?")
    async def explain(self, interaction: discord.Interaction, question: str):
        await interaction.response.defer()

        prompt = f"Explain this clearly and step-by-step for a GCSE student who learns best by being shown how to do things:\n\n{question}"
        answer = await ask_ai(prompt)

        embed = info_embed("Explanation", answer)
        await interaction.followup.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Revise(bot))