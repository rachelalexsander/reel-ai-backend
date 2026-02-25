from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Reel AI backend running"}

@app.post("/score_clips")
def score_clips(clips: list):
    # Simple AI scoring (placeholder)
    scored = [{"clip": c, "score": len(c)} for c in clips]
    return sorted(scored, key=lambda x: x["score"], reverse=True)
