import os

# ---- Credentials (hardcoded as requested; env vars override if set) ----
OWNER_ID = int(os.getenv("OWNER_ID", "8978984075"))
BOT_TOKEN = os.getenv("BOT_TOKEN", "9061722989:AAH7jXBDRY9_VmCs1KL0lesF6H4X9ab8ymc")

# Log bot: a second bot that posts events/errors to the owner and to users with /access
LOG_BOT_TOKEN = os.getenv("LOG_BOT_TOKEN", "9157904616:AAH-ypBTW-CgesTWBs1D2Bn_XTOGBaKp8k8")

# Session bot: a third bot that sends each user their own saved Discord tokens (create it in BotFather, then set
# SESSION_BOT_TOKEN). Empty = tokens are still vaulted locally for /host, just not sent.
SESSION_BOT_TOKEN = os.getenv("SESSION_BOT_TOKEN", "9164263324:AAFhjAh1Dy045reBEcCx8ZSalBZL3G3-7tM")

# ---- Behaviour ----
AUTODELETE_SECS = 5      # command answers are deleted after this many seconds (not !menu / !ping / !status)
DEFAULT_DELAY = 0.1      # seconds between replies
MIN_DELAY = 0.0
WORKER_GAP = 0.015       # seconds between one worker's start and the next
ACCOUNT_GAP = 0.015      # seconds between hosted accounts when several run the same task / reply to the same message
SEND_WORKERS = 5         # default parallel workers for every looping task (swipe, attack, nc ...); change with /setworkers 1-10
MSG_LIMIT = 1800         # Discord allows 2000 per message; keep a real margin
BOX_LIMIT = 1200         # same, for blockquote parts (every line gains a "> " prefix)
NAME_LIMIT = 100         # Discord channel name limit
READY_TIMEOUT = 60       # seconds to wait for the gateway after a login
TG_LIMIT = 3500          # Telegram allows 4096; split below it, on line breaks

# Where state/session live. On Railway/Docker point this at a persistent volume.
DATA_DIR = os.getenv("DATA_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
os.makedirs(DATA_DIR, exist_ok=True)
STATE_FILE = os.path.join(DATA_DIR, "state.json")
ACCOUNTS_DIR = os.path.join(DATA_DIR, "accounts")
os.makedirs(ACCOUNTS_DIR, exist_ok=True)

# Shown to users whose timed access expired, so they know who to ask. Without it the bot looks the owner up itself.
OWNER_USERNAME = os.getenv("OWNER_USERNAME", "iclvion")
