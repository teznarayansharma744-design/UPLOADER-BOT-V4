# URL Uploader Bot (private)

Telegram bot that uploads files from direct links / yt-dlp supported sites. Only `OWNER_ID` can use it.

## Environment variables
- `API_ID`, `API_HASH` - from https://my.telegram.org/apps
- `BOT_TOKEN` - from @BotFather
- `DATABASE_URL` - MongoDB connection string
- `OWNER_ID` - your Telegram user ID
- `BOT_USERNAME` - optional
- `ADMIN`, `BANNED_USERS`, `HTTP_PROXY` - optional

## Render
Web Service -> Language: Docker -> add the variables above -> deploy.
Ping the service URL every 5 min (UptimeRobot) on the free plan so it does not sleep.
