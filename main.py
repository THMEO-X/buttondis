import os
import discord
from discord.ext import commands

from flask import Flask
from threading import Thread
from dotenv import load_dotenv

# ================= LOAD .ENV =================
load_dotenv()  # đọc file .env

# ================= KEEP ALIVE =================
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run_web():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run_web)
    t.start()

# ================= DISCORD BOT =================
intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

class AIButtonView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="AI Button",
        style=discord.ButtonStyle.primary
    )
    async def ai_button(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):
        await interaction.response.send_message(
            "🤖 Bạn vừa bấm AI Button!",
            ephemeral=True
        )

@bot.event
async def on_ready():
    print(f"Bot đã online: {bot.user}")

@bot.command()
async def b(ctx):
    await ctx.send(
        "Nhấn vào AI Button bên dưới:",
        view=AIButtonView()
    )

# ================= RUN =================
keep_alive()

TOKEN = os.getenv("DISCORD_TOKEN")
if not TOKEN:
    raise ValueError("❌ Không tìm thấy DISCORD_TOKEN trong .env")

bot.run(TOKEN)
