
import time
from pyrogram import filters
from pyrogram.types import Message
from pyrogram.enums import ParseMode

from your_bot import app


@app.on_message(filters.command("ping", prefixes="."))
async def ping(_, message: Message):
    start = time.time()

    msg = await message.reply_text("🏓 Checking Ping...")

    end = time.time()
    ping_ms = (end - start) * 1000

    await msg.edit_text(
        f"🏓 **PONG!**\n\n"
        f"⚡ **Ping:** `{ping_ms:.2f} ms`\n"
        f"🤖 **Status:** Online\n"
        f"🎵 **Music Bot:** Running"
    )

