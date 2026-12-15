import discord
from discord.ext import commands
from discord import app_commands
import config
from utils.embeds import success_embed, info_embed

class Setup(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="setup", description="Create all the revision channels and categories")
    @app_commands.checks.has_permissions(administrator=True)
    async def setup(self, interaction: discord.Interaction):
        await interaction.response.defer()

        guild = interaction.guild

        # Categories
        planning = await guild.create_category("📅 Planning")
        lessons = await guild.create_category("📚 Lessons")
        bot_cat = await guild.create_category("🤖 Bot")

        # Planning channels
        await guild.create_text_channel("daily-check-in", category=planning)
        await guild.create_text_channel("timetable", category=planning)
        await guild.create_text_channel("upcoming-exams", category=planning)
        await guild.create_text_channel("homework", category=planning)
        await guild.create_text_channel("progress", category=planning)

        # Subject channels
        for subject in config.SUBJECTS:
            channel = await guild.create_text_channel(subject, category=lessons)
            await channel.send(embed=info_embed(
                f"#{subject}",
                f"Use this channel for everything related to **{subject.replace('-', ' ').title()}**.\n\n"
                f"Commands you can use here:\n"
                f"`/revise` `/quiz` `/flashcard` `/explain`"
            ))

        # Bot channels
        await guild.create_text_channel("bot-commands", category=bot_cat)

        # Post mock exam info
        exams_channel = discord.utils.get(guild.channels, name="upcoming-exams")
        if exams_channel:
            description = "**January Mock Exams**\n\n"
            for date, exams in config.MOCK_EXAMS.items():
                description += f"**{date}**\n"
                for exam in exams:
                    description += f"• {exam}\n"
                description += "\n"

            await exams_channel.send(embed=info_embed("Upcoming Mock Exams", description))

        await interaction.followup.send(embed=success_embed(
            "Setup Complete",
            "All categories and channels have been created successfully!"
        ))

async def setup(bot):
    await bot.add_cog(Setup(bot))