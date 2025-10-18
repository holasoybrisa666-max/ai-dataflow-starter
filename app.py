import os, logging, requests
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from sqlalchemy.orm import Session
from services.db import SessionLocal, init_db
from services.models import Record, Org, KBEntry
from openai import OpenAI

print(">>> RUNNING FROM:", __file__)

# -----------------------------
# 1️ 初始化配置
# -----------------------------
load_dotenv()

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.get("/__debug")
def dbg():
    return {
        "templates_folder": app.template_folder,
        "cwd": os.getcwd(),
        "app_file": __file__
    }

init_db()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ai-dataflow")

# -----------------------------
# -----------------------------
# 2️ AI 函数
# -----------------------------
def summarize(text: str) -> str:
    """总结客户问题"""
    prompt = f"Summarize the following customer message in one concise sentence:\n\n{text}"
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message.content.strip()

def classify_sentiment(text: str) -> str:
    """判断情绪（positive / neutral / negative）"""
    prompt = (
        "Classify the overall sentiment of this message as exactly one word: "
        "positive, neutral, or negative.\n\n" + text
    )
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    s = (completion.choices[0].message.content or "").strip().lower()
    if "positive" in s:
        return "positive"
    if "negative" in s:
        return "negative"
    if "neutral" in s:
        return "neutral"
    return "unknown"

def extract_keywords(text: str) -> list[str]:
    """提取关键词（返回列表）"""
    prompt = f"Extract 3-5 concise keywords (comma separated):\n\n{text}"
    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    content = completion.choices[0].message.content.strip()
    keywords = [k.strip() for k in content.split(",") if k.strip()]
    # 最多保留 5 个，避免太长
    return keywords[:5]

# -----------------------------
# 3️ 数据逻辑
# -----------------------------
def get_context(org_id: int, db: Session) -> str:
    if not org_id:
        return ""
    org = db.query(Org).get(org_id)
    pieces = []
    if org and org.rules:
        pieces.append(f"[Business Rules]\n{org.rules}")
    kbs = db.query(KBEntry).filter(KBEntry.org_id == org_id).limit(30).all()
    for kb in kbs:
        pieces.append(f"- {kb.title}: {kb.content}")
    return "\n".join(pieces)

# -----------------------------
# 4️ 路由
# -----------------------------
@app.get("/")
def home():
    return render_template("index.html")

@app.get("/healthz")
def healthz():
    return {"status": "ok"}

@app.post("/api/ingest")
def ingest():
    data = request.get_json(force=True) or {}
    raw = (data.get("text") or "").strip()
    org_id = data.get("org_id")
    source = data.get("source", "webform")
    if not raw:
        return {"error": "text is required"}, 400

    db = SessionLocal()
    try:
        context = get_context(org_id, db)
        merged = raw if not context else f"{raw}\n\n[Context]\n{context}"
        summary = summarize(merged)
        sentiment = classify_sentiment(merged)
        keywords = extract_keywords(merged)
        category = "support" if "support" in " ".join(keywords).lower() else "other"

        rec = Record(
            org_id=org_id,
            source=source,
            raw_text=raw,
            ai_summary=summary,
            sentiment=sentiment,
            category=category,
            keywords=",".join(keywords)
        )
        db.add(rec)
        db.commit()
        db.refresh(rec)

        out = {
            "id": rec.id,
            "org_id": org_id,
            "summary": rec.ai_summary,
            "sentiment": rec.sentiment,
            "category": rec.category,
            "keywords": keywords,
            "created_at": rec.created_at.isoformat()
        }
    except Exception as e:
        db.rollback()
        logger.exception(e)
        return {"error": str(e)}, 500
    finally:
        db.close()

    notify_n8n(out)
    return out, 201

def notify_n8n(payload: dict):
    url = os.getenv("N8N_WEBHOOK_URL")
    if not url:
        logger.warning("N8N_WEBHOOK_URL is empty; skip posting to n8n.")
        return
    try:
        r = requests.post(url, json=payload, timeout=10)
        logger.info("Post to n8n %s -> %s", url, r.status_code)
        r.raise_for_status()
    except Exception as e:
        logger.exception("n8n webhook failed: %s", e)

# -----------------------------
# 5️ 启动
# -----------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5055)

