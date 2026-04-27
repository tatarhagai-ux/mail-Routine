import feedparser
import anthropic
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from datetime import datetime
import os

FEEDS = [
    # עדכונים ממחקר ותעשייה
    "https://venturebeat.com/category/ai/feed/",
    "https://techcrunch.com/category/artificial-intelligence/feed/",
    "https://www.theverge.com/ai-artificial-intelligence/rss/index.xml",
    "https://feeds.arstechnica.com/arstechnica/technology-lab",
    "https://www.technologyreview.com/feed/",
    "https://huggingface.co/blog/feed.xml",
]

RECIPIENT = "tatarhagai@gmail.com"


def fetch_headlines(max_per_feed=4):
    items = []
    for url in FEEDS:
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries[:max_per_feed]:
                title = entry.get("title", "").strip()
                summary = entry.get("summary", "")[:400].strip()
                source = feed.feed.get("title", url)
                if title:
                    items.append({"title": title, "summary": summary, "source": source})
        except Exception as e:
            print(f"Feed error ({url}): {e}")
    return items


def generate_digest(items):
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    headlines_text = "\n".join(
        f"[{item['source']}] {item['title']} — {item['summary']}"
        for item in items[:18]
    )

    today = datetime.now().strftime("%d/%m/%Y")

    response = client.messages.create(
        model="claude-opus-4-7",
        max_tokens=700,
        messages=[
            {
                "role": "user",
                "content": f"""אתה עורך ניוזלטר AI יומי בעברית. להלן כותרות חדשות ה-AI של היום ({today}):

{headlines_text}

כתוב סיכום יומי בפורמט הזה בדיוק (אל תסטה ממנו):

**[כותרת ראשונה — משפט קצר ומעניין]**
[פסקה קצרה, 2–3 שורות. בחר את הסיפור המשמעותי ביותר מהיום.]

**[כותרת שנייה — משפט קצר ומעניין]**
*[תת-כותרת: הקשר או פרט מפתיע אחד]*
[פסקה קצרה, 2–3 שורות. בחר סיפור שני מעניין.]

כללים: עברית בלבד. קצר, קוֹלֵחַ, ללא ז'רגון מיותר. בחר מה שבאמת חדש ומשמעותי היום.""",
            }
        ],
    )

    return response.content[0].text


def send_email(body):
    today = datetime.now().strftime("%d/%m/%Y")

    msg = MIMEMultipart("alternative")
    msg["Subject"] = f"🤖 AI היום | {today}"
    msg["From"] = os.environ["GMAIL_USER"]
    msg["To"] = RECIPIENT

    msg.attach(MIMEText(body, "plain", "utf-8"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(os.environ["GMAIL_USER"], os.environ["GMAIL_APP_PASSWORD"])
        server.sendmail(os.environ["GMAIL_USER"], RECIPIENT, msg.as_string())


def main():
    print("Fetching headlines...")
    items = fetch_headlines()
    print(f"Got {len(items)} items from feeds.")

    print("Generating digest with Claude...")
    digest = generate_digest(items)
    print("Digest:\n", digest)

    print("Sending email...")
    send_email(digest)
    print("Done — digest sent to", RECIPIENT)


if __name__ == "__main__":
    main()
