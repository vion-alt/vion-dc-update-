# vion's bot - Telegram-controlled Discord bot

Control a Discord account from Telegram. Log in by sending your Discord user token to the bot. The account stays hosted across restarts.

Telegram ID and bot token are in `config.py` (env vars `OWNER_ID` / `BOT_TOKEN` override them).

## Install

The bot needs `discord.py-self` — the fork that accepts user tokens. Plain `discord.py` and the abandoned
`discord` package share the same import name and will break it (`module 'discord' has no attribute 'Intents'`).
Always install through `setup.sh` so the wrong one is removed first: