from pyrogram import Client, filters
from plugins.config import Config

# Runs before every other handler (group -100). Anyone except OWNER_ID is ignored.

@Client.on_message(filters.incoming & ~filters.user(Config.OWNER_ID), group=-100)
async def owner_only_message(bot, message):
    message.stop_propagation()


@Client.on_callback_query(~filters.user(Config.OWNER_ID), group=-100)
async def owner_only_callback(bot, query):
    await query.answer("This is a private bot.", show_alert=True)
    query.stop_propagation()
