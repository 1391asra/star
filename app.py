from flask import Flask
import random

app = Flask(__name__)

BASES = ["A", "T", "C", "G"]
COMPLEMENT = {"A": "T", "T": "A", "C": "G", "G": "C"}

HTML_PAGE = """<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>StarDNA 🧬⭐</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        html, body {
            min-height: 100vh;
            background: radial-gradient(ellipse at center, #0a1a3a 0%, #000814 60%, #000000 100%);
            font-family: 'Segoe UI', Tahoma, sans-serif;
            color: #e0f7ff;
            overflow-x: hidden;
        }
        body {
            display: flex;
            align-items: center;
            justify-content: center;
            position: relative;
        }
        .stars {
            position: fixed;
            inset: 0;
            pointer-events: none;
            background-image:
                radial-gradient(2px 2px at 20% 30%, #fff, transparent),
                radial-gradient(1px 1px at 80% 20%, #8ef, transparent),
                radial-gradient(1px 1px at 40% 70%, #fff, transparent),
                radial-gradient(2px 2px at 60% 80%, #4de, transparent),
                radial-gradient(1px 1px at 90% 60%, #fff, transparent),
                radial-gradient(1px 1px at 10% 90%, #fff, transparent),
                radial-gradient(2px 2px at 75% 10%, #aef, transparent);
            background-size: 200% 200%;
            animation: twinkle 6s ease-in-out infinite alternate;
            opacity: 0.7;
            z-index: 0;
        }
        @keyframes twinkle {
            from { opacity: 0.35; transform: scale(1); }
            to   { opacity: 0.9;  transform: scale(1.05); }
        }
        .container {
            position: relative;
            z-index: 1;
            text-align: center;
            padding: 2rem 1rem;
            width: 100%;
        }
        .title {
            font-size: clamp(2rem, 6vw, 3.5rem);
            background: linear-gradient(90deg, #00d4ff, #00ffcc, #4de0ff);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
            letter-spacing: 3px;
            text-shadow: 0 0 40px rgba(0, 212, 255, 0.5);
            margin-bottom: 0.5rem;
            font-weight: 800;
        }
        .subtitle {
            font-size: clamp(0.9rem, 2.5vw, 1.1rem);
            color: #7fd8ff;
            margin-bottom: 2rem;
            letter-spacing: 2px;
        }
        .dna-wrapper {
            perspective: 900px;
            height: 380px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 1.5rem auto;
        }
        .dna {
            position: relative;
            width: 180px;
            height: 340px;
            transform-style: preserve-3d;
            animation: rotateDna 8s linear infinite;
        }
        @keyframes rotateDna {
            from { transform: rotateY(0deg); }
            to   { transform: rotateY(360deg); }
        }
        .rung {
            position: absolute;
            left: 50%;
            top: calc(var(--i) * 26px);
            transform: translateX(-50%) rotateY(calc(var(--i) * 30deg));
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .base {
            width: 22px;
            height: 22px;
            border-radius: 50%;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 11px;
            font-weight: 700;
            color: #001018;
            box-shadow: 0 0 14px currentColor, inset 0 0 6px rgba(255,255,255,0.5);
        }
        .base-a { background: #00d4ff; color: #001018; }
        .base-t { background: #00ffcc; color: #001018; }
        .base-c { background: #4de0ff; color: #001018; }
        .base-g { background: #7fdcff; color: #001018; }
        .bond {
            width: 80px;
            height: 3px;
            background: linear-gradient(90deg, #00d4ff, #00ffcc);
            box-shadow: 0 0 10px #00d4ff;
            opacity: 0.85;
            border-radius: 2px;
        }
        .caption {
            margin-top: 1.5rem;
            font-size: 0.8rem;
            color: #4a7a99;
            letter-spacing: 1px;
        }
        @media (max-width: 600px) {
            .dna-wrapper { height: 320px; }
            .dna { width: 130px; height: 280px; }
            .bond { width: 50px; height: 2px; }
            .base { width: 16px; height: 16px; font-size: 9px; }
            .rung { top: calc(var(--i) * 22px); gap: 5px; }
            .subtitle { margin-bottom: 1rem; }
        }
    </style>
</head>
<body>
    <div class="stars"></div>
    <main class="container">
        <h1 class="title">StarDNA</h1>
        <p class="subtitle">مارپیچ حیات ستاره‌ای</p>
        <div class="dna-wrapper">
            <div class="dna">
                RUNGS
            </div>
        </div>
        <p class="caption">مدل شماتیک DNA — نه بازسازی واقعی ژنوم</p>
    </main>
</body>
</html>"""


def build_rungs():
    parts = []
    for i in range(12):
        left = random.choice(BASES)
        right = COMPLEMENT[left]
        parts.append(
            f'<div class="rung" style="--i: {i};">'
            f'<span class="base base-{left.lower()}">{left}</span>'
            f'<span class="bond"></span>'
            f'<span class="base base-{right.lower()}">{right}</span>'
            f'</div>'
        )
    return "".join(parts)


@app.route("/")
def home():
    return HTML_PAGE.replace("RUNGS", build_rungs())


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
