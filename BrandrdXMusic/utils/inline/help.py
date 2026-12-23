@app.on_message(filters.command("help", prefixes="."))
async def help_command(_, message: Message):

    help_text = """
🎵 **MUSIC BOT HELP MENU** 🎵

**🎧 Music Commands**
• `.play` - Play music
• `.pause` - Pause music
• `.resume` - Resume music
• `.skip` - Skip current song
• `.stop` - Stop music
• `.end` - End playback
• `.queue` - Show music queue

**🤖 Bot Commands**
• `.ping` - Check bot ping
• `.help` - Show help menu
• `.start` - Start the bot

**✨ Powered By:** Music Bot
"""

    await message.reply_text(help_text)


@app.on_message(filters.command("start", prefixes="."))
async def start_command(_, message: Message):

    await message.reply_text(
        "🎵 **Welcome to Music Bot!**\n\n"
        "Type `.help` to see all commands."
    )
    
