import discord
from discord.ext import commands
from tortoise import Tortoise
import os
from src.server.app.payment import app as quart_app

class ValoTournBot(commands.AutoShardedBot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        
        super().__init__(
            command_prefix="v!",
            intents=intents,
            help_command=None
        )

    async def setup_hook(self):
        # Connect Database
        await Tortoise.init(
            db_url=os.getenv("DB_URL"),
            modules={'models': ['src.models.esports.tourney', 'src.models.esports.scrims']}
        )
        await Tortoise.generate_schemas()
        print("Database Connected.")
        
        # Load Cogs
        await self.load_extension("src.cogs.esports.slash.scrims")
        # await self.load_extension("src.cogs.esports.slash.tourney") # Add other cogs here

    async def on_ready(self):
        print(f"Logged in as {self.user} (ID: {self.user.id})")
        print("ValoTourn is ready.")

    async def start_web_server(self):
        """Runs the Quart server for Razorpay checkouts on port 5000"""
        print("Starting Quart Payment Server...")
        quart_app.bot = self # Give Quart access to the bot
        await quart_app.run_task(host="0.0.0.0", port=5000)