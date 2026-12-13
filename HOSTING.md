# Hosting on VisiHost

1. Upload the whole folder (or the zip) as a Python app.
2. Build command: `bash setup.sh` — start command: `python main.py`. Or build the included `Dockerfile`,
   which does the same install. No web port is needed.
3. Environment variables (optional, `config.py` already has defaults):
   - `OWNER_ID` — your Telegram user id
   - `BOT_TOKEN` — the control bot
   - `LOG_BOT_TOKEN` — the log bot
   - `DATA_DIR` — point this at the persistent volume, e.g. `/data`
4. Add a persistent volume and mount it at `/data`, otherwise the hosted tokens are lost on every redeploy.
5. Restart the process after the first start so `data/` is created on the volume.
6. In Telegram send `/menu`, tap **Add account**, paste the user token.

## Common failures

**`module 'discord' has no attribute 'Intents'`** — a different `discord` package is installed over the one
this bot needs. `setup.sh` uninstalls `discord`, `discord.py` and `discord.py-self`, then reinstalls only
`discord.py-self`. If your panel has no build step, run this once from the console: