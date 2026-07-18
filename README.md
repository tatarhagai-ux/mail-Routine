# mail-Routine — Daily AI Digest

Sends a short daily email (in Hebrew) summarizing new AI features and news, generated
from RSS feeds and Claude. Runs via GitHub Actions on a schedule (`.github/workflows/daily_ai_digest.yml`,
currently `07:00 UTC`).

## Required GitHub repository secrets

The workflow needs these three secrets configured under **Settings → Secrets and variables → Actions**
before it can run successfully:

| Secret | Description |
|---|---|
| `ANTHROPIC_API_KEY` | API key from [console.anthropic.com](https://console.anthropic.com) used to generate the digest text |
| `GMAIL_USER` | The Gmail address the digest is sent from |
| `GMAIL_APP_PASSWORD` | A Gmail [App Password](https://myaccount.google.com/apppasswords) for `GMAIL_USER` (not the regular account password) |

Without all three secrets set, every run fails immediately when calling the Anthropic API
(`Could not resolve authentication method`) before it ever attempts to send mail.

## Status

As of 2026-07-18, the `Daily AI Digest` workflow is **disabled** (it was manually disabled on
2026-05-09 after every run failed from 2026-04-28 through 2026-05-09 due to the secrets above
never having been configured). No digest email has ever been sent successfully.

To resume daily digests:
1. Add the three secrets listed above in the repo settings.
2. Re-enable the workflow (**Actions → Daily AI Digest → Enable workflow**).
3. Optionally trigger it manually once via **Run workflow** to confirm it sends successfully.

## Local run

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=...
export GMAIL_USER=...
export GMAIL_APP_PASSWORD=...
python fetch_and_send.py
```
