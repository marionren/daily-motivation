# daily-alignment

A GitHub Actions workflow that sends a personalized morning alignment message to Telegram every weekday at 6:45am Pacific.

The message is generated fresh each day by Claude — covering work priorities, personal projects, and a daily reframe.

---

## How it works

1. GitHub Actions wakes up at 6:45am PT on weekdays (runs in the cloud, your computer doesn't need to be on)
2. It runs `send_message.py`
3. That script calls the Anthropic API to generate a personalized message
4. The message is sent to your Telegram via your bot

---

## Setup

### 1. Create a Telegram bot
- Message [@BotFather](https://t.me/botfather) on Telegram
- Send `/newbot` and follow the prompts
- Copy the token it gives you

### 2. Get your Telegram chat ID
- Message your new bot anything
- Open this URL in your browser (replace with your token):
  `https://api.telegram.org/bot<YOUR_TOKEN>/getUpdates`
- Find the `"id"` number under `"chat"` — that's your chat ID

### 3. Add secrets to this repo
Go to **Settings → Secrets and variables → Actions → New repository secret** and add:

| Secret name | Value |
|---|---|
| `ANTHROPIC_API_KEY` | Your Anthropic API key |
| `TELEGRAM_BOT_TOKEN` | Your bot token from BotFather |
| `TELEGRAM_CHAT_ID` | Your chat ID from step 2 |
| `ALIGNMENT_SYSTEM_PROMPT` | Your personal goals and instructions for Claude (see below) |

### What to put in ALIGNMENT_SYSTEM_PROMPT
Paste in plain text — no code, no formatting. Describe yourself, your goals, how you want the message to feel, and any rules about format or tone. This is the only place your personal context lives, and only you can see it.

### 4. Push this repo
That's it. The workflow runs automatically on schedule.

---

## Test it manually
Go to **Actions → Daily Alignment Message → Run workflow** to trigger it immediately without waiting for the schedule.

---

## Adjust the send time
Edit `.github/workflows/daily_message.yml` and change the cron line:
- `45 13 * * 1-5` = 6:45am PDT (summer, UTC-7)
- `45 14 * * 1-5` = 6:45am PST (winter, UTC-8)

---

## Customize the message
Edit the `SYSTEM_PROMPT` in `send_message.py` — that's where the goals and instructions live.
