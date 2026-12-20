"""Generate tasteful abstract editorial card art. No photographic people."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import math, os, random

OUT = "site/media"
os.makedirs(OUT, exist_ok=True)

FONT_D = "/usr/share/fonts/truetype/macos/Inter-SemiBold.ttf"
FONT_M = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
if not os.path.exists(FONT_D):
    FONT_D = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
if not os.path.exists(FONT_M):
    FONT_M = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

CARDS = [
    ("card-flux1.webp", "FLUX.1", "IMAGE  /  2024-25", (18, 16, 28), (92, 64, 196), (232, 214, 255)),
    ("card-flux2.webp", "FLUX.2", "IMAGE  /  2026", (10, 14, 22), (36, 168, 196), (214, 255, 92)),
    ("card-qwen-image.webp", "QWEN-IMAGE", "IMAGE  /  2025", (12, 18, 16), (28, 140, 112), (214, 255, 176)),
    ("card-hidream.webp", "HIDREAM", "IMAGE  /  2025", (22, 12, 18), (196, 72, 108), (255, 214, 196)),
    ("card-hunyuanimage.webp", "HUNYUAN 3.0", "IMAGE  /  2025", (8, 16, 28), (48, 96, 220), (186, 220, 255)),
    ("card-sd35.webp", "SD 3.5", "IMAGE  /  2024-25", (16, 14, 12), (196, 132, 48), (255, 232, 186)),
    ("card-wan21.webp", "WAN 2.1", "VIDEO  /  2025", (10, 12, 20), (64, 88, 220), (196, 214, 255)),
    ("card-mochi.webp", "MOCHI 1", "VIDEO  /  2024-25", (14, 10, 18), (168, 64, 196), (244, 206, 255)),
    ("card-deepseek-r1.webp", "DEEPSEEK-R1", "LLM  /  2025", (8, 12, 22), (32, 92, 196), (176, 214, 255)),
    ("card-deepseek-v3.webp", "DEEPSEEK-V3", "LLM  /  2025", (10, 14, 18), (24, 148, 164), (186, 244, 236)),
    ("card-deepseek-v32.webp", "V3.2", "LLM  /  2025", (12, 10, 20), (88, 72, 220), (214, 206, 255)),
    ("card-qwen3.webp", "QWEN3", "LLM  /  2025", (10, 16, 14), (36, 156, 96), (206, 255, 196)),
    ("card-qwen35.webp", "QWEN3.5", "LLM  /  2026", (8, 14, 18), (20, 132, 168), (186, 236, 255)),
    ("card-qwen36.webp", "QWEN3.6", "LLM  /  2026", (12, 16, 10), (72, 148, 48), (220, 255, 176)),
    ("card-llama4.webp", "LLAMA 4", "LLM  /  2025", (16, 12, 10), (196, 96, 48), (255, 220, 186)),
    ("card-ollama.webp", "OLLAMA", "LOCAL  /  LLM", (12, 12, 14), (220, 220, 214), (214, 255, 92)),
    ("card-abliterated.webp", "ABLITERATED", "LOCAL  /  LLM", (14, 10, 12), (196, 48, 72), (255, 206, 196)),
    ("card-lmstudio.webp", "LM STUDIO", "LOCAL  /  LLM", (10, 12, 16), (72, 108, 196), (206, 220, 255)),
    ("card-llamacpp.webp", "LLAMA.CPP", "LOCAL  /  LLM", (12, 14, 12), (88, 140, 72), (214, 236, 186)),
    ("safe-night.webp", "", "", (8, 10, 16), (48, 72, 140), (220, 228, 255)),
    ("safe-linen.webp", "", "", (22, 18, 14), (168, 132, 88), (255, 236, 210)),
    ("safe-chrome.webp", "", "", (12, 14, 16), (120, 132, 148), (230, 236, 242)),
    ("safe-ember.webp", "", "", (18, 10, 8), (196, 84, 40), (255, 214, 176)),
    ("safe-tide.webp", "", "", (8, 14, 18), (32, 112, 140), (186, 230, 236)),
    ("safe-ink.webp", "", "", (10, 10, 12), (70, 70, 78), (236, 232, 224)),
]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def make(name, title, kicker, bg, accent, glow, w=960, h=640):
    rnd = random.Random(name)
    img = Image.new("RGB", (w, h), bg)
    px = img.load()
    for y in range(h):
        t = y / (h - 1)
        c = lerp(bg, lerp(bg, accent, 0.35), t)
        for x in range(w):
            px[x, y] = c
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    # soft orbs
    for i in range(5):
        cx = rnd.randint(-80, w + 40)
        cy = rnd.randint(-60, h + 40)
        r = rnd.randint(140, 340)
        col = accent if i % 2 == 0 else glow
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (38,))
    # thin editorial rules
    for i in range(7):
        y = 70 + i * 78
        d.line((48, y, w - 48, y), fill=(255, 255, 255, 18), width=1)
    # arc
    d.arc((w * 0.42, -80, w + 80, h * 0.9), 200, 340, fill=glow + (90,), width=3)
    d.arc((w * 0.48, -40, w + 40, h * 0.82), 210, 330, fill=accent + (70,), width=2)
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    img = img.filter(ImageFilter.GaussianBlur(radius=0.4))
    # grain
    grain = Image.new("RGB", (w, h))
    gp = grain.load()
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            v = rnd.randint(0, 28)
            gp[x, y] = (v, v, v)
            if x + 1 < w:
                gp[x + 1, y] = (v, v, v)
            if y + 1 < h:
                gp[x, y + 1] = (v, v, v)
                if x + 1 < w:
                    gp[x + 1, y + 1] = (v, v, v)
    img = Image.blend(img, grain, 0.08)
    if title:
        draw = ImageDraw.Draw(img)
        f_k = ImageFont.truetype(FONT_M, 22)
        f_t = ImageFont.truetype(FONT_D, 78 if len(title) < 12 else 58)
        draw.text((56, 56), kicker, font=f_k, fill=glow)
        draw.text((52, h - 168), title, font=f_t, fill=(246, 243, 236))
        draw.rectangle((56, h - 58, 148, h - 54), fill=glow)
    img.save(os.path.join(OUT, name), "WEBP", quality=82, method=6)
    print(name)


if __name__ == "__main__":
    for row in CARDS:
        make(*row)
