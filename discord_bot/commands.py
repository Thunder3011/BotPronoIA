import discord
from discord.ext import commands
from discord import app_commands

from core.config import settings
from database.database import fetch_all


intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"✅ Bot connecté : {bot.user}")


@bot.tree.command(name="ping", description="Tester si le bot répond")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("🏓 Pong !")


@bot.tree.command(name="matchs", description="Afficher les matchs enregistrés")
async def matchs(interaction: discord.Interaction):
    await interaction.response.defer()

    rows = fetch_all("""
        SELECT home_team, away_team, match_date, status
        FROM matches
        ORDER BY match_date ASC
        LIMIT 10
    """)

    if not rows:
        await interaction.followup.send("Aucun match enregistré.")
        return

    message = "📅 **Matchs enregistrés :**\n\n"

    for row in rows:
        home_team, away_team, match_date, status = row
        message += f"⚽ **{home_team}** vs **{away_team}**\n"
        message += f"🕒 {match_date}\n"
        message += f"📌 Statut : `{status}`\n\n"

    await interaction.followup.send(message)


def lancer_bot():
    bot.run(settings.DISCORD_TOKEN)