import discord
from discord.ext import commands
from discord import app_commands
from datetime import datetime, date
from utils.data import load_user, save_user
from utils.embeds import success_embed, info_embed, warning_embed
import config

class Daily(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="daily", description="Do your daily revision check-in")
    async def daily(self, interaction: discord.Interaction):
        user_id = interaction.user.id
        data = load_user(user_id)

        today = date.today().isoformat()
        last = data.get("last_checkin")

        if last == today:
            await interaction.response.send_message(
                embed=warning_embed("Already checked in", "You’ve already done your daily check-in today. Come back tomorrow!"),
                ephemeral=True
            )
            return

        # Update streak
        if last:
            last_date = date.fromisoformat(last)
            if (date.today() - last_date).days == 1:
                data["streak"] += 1
            else:
                data["streak"] = 1
        else:
            data["streak"] = 1

        data["last_checkin"] = today
        data["total_sessions"] += 1
        save_user(user_id, data)

        # Suggest focus based on weak topics + priority
        weak = data.get("weak_topics", [])
        suggestion = "Start with a subject you find hardest today."

        if weak:
            suggestion = f"Focus on these weak topics today:\n• " + "\n• ".join(weak[:5])
        else:
            # Fallback to high priority subjects
            high_priority = [s for s, p in config.PRIORITY.items() if p >= 4]
            suggestion = "Recommended focus today:\n• " + "\n• ".join(high_priority)

        embed = success_embed(
            f"Daily Check-in Complete 🔥",
            f"**Current streak:** {data['streak']} day(s)\n"
            f"**Total sessions:** {data['total_sessions']}\n\n"
            f"{suggestion}\n\n"
            f"Use `/revise`, `/quiz` or `/flashcard` to start."
        )

        await interaction.response.send_message(embed=embed)

async def setup(bot):
    await bot.add_cog(Daily(bot))