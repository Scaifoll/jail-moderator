# Jail Moderator

Telegram group moderation with aiogram. Route reports to a private channel, track warnings and manage chat restrictions.

[![Checks](https://github.com/Scaifoll/jail-moderator/actions/workflows/check.yml/badge.svg)](https://github.com/Scaifoll/jail-moderator/actions/workflows/check.yml)

## Try it in a test group

1. Copy [.env.example](.env.example) to `.env`. Set a new `BOT_TOKEN`, numeric `ADMIN_IDS` separated by commas and a private `REPORT_CHANNEL_ID`.
2. Let the bot post in the report channel. Grant moderation privileges only in a dedicated test group. Reports include message content and sender information.
3. Reply to a message with `/report`. Open `/admin_menu` from an authorized account to try the controls.

| Command | Handler |
| --- | --- |
| `/report` | [Forward a report to moderators](handlers/report.py) |
| `/admin_menu` | [Warnings, mutes and bans](handlers/admin_menu.py) |
| `/delete` | [Admin removal of another bot’s message with a link button](handlers/delete_ads.py) |
| `/rules` · `/help` | [Group guidelines](handlers/rules.py) and commands |
| `/start_game` · `/join_game` | [Two-player Battleship](handlers/game.py) |

This is a single-process development build. Warnings use a local JSON file. Pending timers and games do not survive restart. The CI check registers the handlers offline. Live Telegram permissions need a separate test.

## Local setup

Use Python 3.12 from the repository root in an activated virtual environment.

```sh
python -m pip install -r requirements.txt
python -c "from bot import create_dispatcher; create_dispatcher()"
python bot.py
```
