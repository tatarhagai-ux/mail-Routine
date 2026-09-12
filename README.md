# mail-Routine — Daily AI Digest

Sends a short daily email with the day's most interesting AI news, written
in Hebrew, to `tatarhagai@gmail.com`.

## How it works

`.github/workflows/daily_ai_digest.yml` runs `fetch_and_send.py` on a
schedule (07:00 UTC daily, plus manual `workflow_dispatch`):

1. `fetch_headlines()` pulls the latest entries from six AI news RSS feeds
   (VentureBeat, TechCrunch, The Verge, Ars Technica, MIT Technology
   Review, Hugging Face).
2. `generate_digest()` sends those headlines to the Claude API and asks
   for a two-paragraph Hebrew summary of the most significant items.
3. `send_email()` emails the result via Gmail SMTP.

## Required GitHub Actions secrets

The workflow needs three repository secrets (Settings → Secrets and
variables → Actions) before it can run successfully:

| Secret | Purpose |
|---|---|
| `ANTHROPIC_API_KEY` | Calls the Claude API to write the digest |
| `GMAIL_USER` | The Gmail address the digest is sent from |
| `GMAIL_APP_PASSWORD` | A [Gmail app password](https://myaccount.google.com/apppasswords) for that address (not the account password) |

**Current status:** none of these secrets are configured yet. Every
scheduled run so far has failed at the "Send AI Digest" step with
`Could not resolve authentication method` before it ever reaches Claude
or Gmail, and the workflow's schedule trigger has been off since
2026-05-09. Add the three secrets above, re-enable the workflow, and
trigger it once manually to confirm an email arrives.

## Running locally

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...
export GMAIL_USER=...
export GMAIL_APP_PASSWORD=...
python fetch_and_send.py
```
