"""
WhatsApp Bot Webhook Integration (Week 4 Curriculum)
Connects the Digital Twin to WhatsApp via Twilio's Messaging API.
"""
import os
import re
from xml.sax.saxutils import escape
from fastapi import FastAPI, Form, Response
from src.twin import DigitalTwin

app = FastAPI(title="Digital Twin WhatsApp Webhook")
twin = DigitalTwin(name=os.getenv("USER_NAME", "Jezreal Momoh"))


def format_for_mobile(text: str, max_chars: int = 1000) -> str:
    """
    Formats AI output for mobile WhatsApp screens (Week 4 Episode 17):
    1. Strips Markdown headers (#) and emphasis (*)
    2. Enforces a 1,000-character mobile display limit
    """
    cleaned = re.sub(r"^#{1,6}\s*", "", text, flags=re.MULTILINE)
    cleaned = re.sub(r"\*{1,2}([^*]+)\*{1,2}", r"\1", cleaned)
    cleaned = cleaned.strip()
    if len(cleaned) > max_chars:
        cleaned = cleaned[: max_chars - 3].rstrip() + "..."
    return cleaned


@app.post("/whatsapp")
async def whatsapp_webhook(
    Body: str = Form(""),
    From: str = Form(""),
    NumMedia: int = Form(0),
):
    """
    Twilio sends an HTTP POST request to this endpoint whenever a WhatsApp user
    sends a message to your Twilio WhatsApp number.
    """
    print(f"[WhatsApp Incoming] From: {From} | Body: {Body} | Media: {NumMedia}")

    if NumMedia > 0 and not Body.strip():
        reply_text = (
            "Hi! I received your media attachment, but I currently process text messages only. "
            "Please type your question and I will be glad to help!"
        )
    else:
        result = twin.chat(
            user_message=Body,
            enable_rag=True,
            enable_tools=True,
            enable_guardrails=True,
            enable_red_team=True,
        )
        reply_text = format_for_mobile(result["final_response"])

    safe_xml_reply = escape(reply_text)
    twiml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Message>{safe_xml_reply}</Message>
</Response>"""

    return Response(content=twiml_response, media_type="application/xml")


@app.get("/")
def health_check():
    return {"status": "ok", "service": "ATF Digital Twin WhatsApp Webhook"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("whatsapp_bot:app", host="0.0.0.0", port=8000, reload=True)
