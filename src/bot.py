import os
import asyncio
from dotenv import load_dotenv
from src.core.Bot import ValoTournBot

# Load environment variables from .env
load_dotenv()

async def main():
    bot = ValoTournBot()
    
    # FIX: Use asyncio.create_task() instead of bot.loop.create_task()
    # This safely schedules the web server to run in the background
    asyncio.create_task(bot.start_web_server())
    
    # Start the Discord Bot
    await bot.start(os.getenv("DISCORD_TOKEN"))

if __name__ == "__main__":
    asyncio.run(main())