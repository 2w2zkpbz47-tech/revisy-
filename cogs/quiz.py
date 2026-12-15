import discord
from discord.ext import commands
from discord import app_commands
from utils.ai import ask_ai
from utils.data import update_topic_performance, load_user
from utils.embeds import info_embed, success_embed, error_embed
from utils.topics import get_topics
import config
import re

class Quiz(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="quiz", description="Generate a short quiz on a topic")
    @app_commands.describe(
        subject="Which subject?",
        topic="Which topic? (leave blank for a weak topic)"
    )
    @app_commands.choices(subject=[
        app_commands.Choice(name=s.replace("-", " ").title(), value=s) for s in config.SUBJECTS
    ])
    async def quiz(self, interaction: discord.Interaction, subject: str, topic: str = None):
        await interaction.response.defer()

        user_data = load_user(interaction.user.id)

        # If no topic given, pick a weak one
        if not topic:
            weak = [t for t in user_data.get("weak_topics", []) if subject in t.lower() or True]
            if weak:
                topic = weak[0]
            else:
                topics = get_topics(subject)
                topic = topics[0] if topics else "general"

        prompt = f"""
        Create a short GCSE quiz (3 questions) on the topic "{topic}" for the subject "{subject}".
        Make the questions clear and suitable for foundation/higher mixed level.
        After the questions, provide the answers and short explanations.
        Format it nicely.
        """

        quiz_content = await ask_ai(prompt)

        embed = info_embed(
            f"Quiz: {topic}",
            quiz_content + "\n\n*Reply with your answers and I’ll help mark them, or just use this for practice.*"
        )
        await interaction.followup.send(embed=embed)

    @app_commands.command(name="score", description="Record how you did on a topic (0-100%)")
    @app_commands.describe(
        topic="The topic you practised",
        score="Your score as a percentage (e.g. 70)"
    )
    async def score(self, interaction: discord.Interaction, topic: str, score: int):
        if score < 0 or score > 100:
            await interaction.response.send_message(
                embed=error_embed("Invalid score", "Please enter a score between 0 and 100."),
                ephemeral=True
            )
            return

        mastery = update_topic_performance(interaction.user.id, topic, score / 100)

        embed = success_embed(
            "Score Recorded",
            f"**Topic:** {topic}\n"
            f"**Score:** {score}%\n"
            f"**Current mastery:** {mastery.title()}\n\n"
            f"The bot will now prioritise this topic more or less in your future revision."
        )
        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Quiz(bot))