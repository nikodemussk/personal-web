#!/usr/bin/env python3
"""Reproduce the option-5 still placements and write typed layout modules."""

from __future__ import annotations

import random
from pathlib import Path

WORDS = [
    "wanderlust", "midnight-blue", "reverie", "solace", "serenity", "tranquil",
    "luminous", "radiant", "twilight", "starlight", "moonlit", "sunrise", "sunset",
    "meadow", "valley", "mountain", "summit", "canyon", "harbour", "shore", "waves",
    "current", "undertow", "lullaby", "sonnet", "prose", "letters", "postcards",
    "polaroid", "diary", "notebook", "pencil", "sketch", "canvas", "brushstroke",
    "palette", "hue", "tone", "contrast", "highlight", "silhouette", "outline",
    "contour", "reflection", "ripple", "droplet", "snowfall", "frost", "blossom",
    "orchard", "harvest", "bonfire", "candle", "hearth", "lamplight", "streetlight",
    "crosswalk", "skyline", "rooftop", "balcony", "alley", "cafe", "bookshop",
    "library", "museum", "gallery", "theatre", "encore", "applause", "overture",
    "prelude", "finale", "interlude", "daydream", "wishes", "promises", "secrets",
    "riddles", "questions", "answers", "maybe", "someday", "tomorrow", "yesterday",
    "always", "never", "forever", "almost", "enough", "dream", "soul", "timeless",
    "quiet", "wander", "still", "drift", "echo", "light", "shadow", "memory",
    "moment", "breathe", "journey", "wonder", "grace", "calm", "silence", "midnight",
    "dawn", "dusk", "rain", "ocean", "tide", "horizon", "stars", "moon", "sun",
    "bloom", "ember", "spark", "flicker", "glow", "haze", "mist", "fog", "velvet",
    "linen", "paper", "ink", "pages", "chapters", "verses", "poetry", "rhythm",
    "melody", "harmony", "tempo", "pulse", "heartbeat", "tender", "gentle", "honest",
    "humble", "curious", "restless", "hopeful", "faithful", "brave", "becoming",
    "growing", "learning", "unfolding", "seeking", "finding", "losing", "letting",
    "remember", "forget", "hold", "release", "linger", "pause", "return", "arrive",
    "depart", "home", "roots", "wings", "sky", "clouds", "wind", "autumn", "winter",
    "spring", "summer", "petals", "garden", "forest", "river", "stone", "glass",
    "mirror", "window", "doorway", "stairs", "streets", "city", "lanterns", "neon",
    "trains", "platforms", "tickets", "maps", "compass", "north", "coffee", "tea",
    "mornings", "evenings", "sundays", "weekends", "laughter", "tears", "warmth",
    "comfort", "solitude", "together", "alone", "family", "friends", "strangers",
    "kindness", "patience", "courage", "purpose", "meaning", "truth", "beauty",
    "elegance", "simplicity", "balance", "stillness", "motion", "focus", "clarity",
    "chaos", "order", "code", "craft", "build", "create", "design", "imagine",
    "photograph", "film", "grain", "frame", "lens", "exposure", "blur", "shutter",
    "colour", "monochrome", "texture", "whisper", "murmur", "sigh", "song", "chorus",
    "vinyl", "radio", "static", "signal", "distance", "closeness", "longing",
    "belonging", "origin", "destiny", "chance", "fate", "serendipity", "infinity",
    "eternal", "fleeting", "ephemeral", "softly", "slowly", "deeply", "quietly",
    "freely", "gratitude", "faith", "hope", "love", "joy", "peace", "awe",
    "nostalgia", "youth", "age", "wisdom", "story", "legacy",
]

FORBIDDEN = ("niko", "nikodemus", "kohar", "stanley")
SIZES = (11, 13, 15, 18, 24)
WEIGHTS = (4, 5, 3, 1.2, 0.4)
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "src" / "layout"


def unique_words() -> list[str]:
    words = list(dict.fromkeys(WORDS))
    if len(words) != len(WORDS):
        raise SystemExit("word list contains duplicates")
    hits = [w for w in words if any(part in w.lower() for part in FORBIDDEN)]
    if hits:
        raise SystemExit(f"name leaked into mix: {hits}")
    return words


def place(
    width: int,
    height: int,
    cx: float,
    cy: float,
    sx: float,
    sy: float,
    k: float,
    exclude: tuple[tuple[int, int, int, int], ...],
) -> list[dict[str, float | int | str]]:
    random.seed(7)
    pool = unique_words()
    random.shuffle(pool)
    items: list[dict[str, float | int | str]] = []
    for _ in range(5000):
        x = int(random.gauss(cx, sx))
        y = (
            int(random.uniform(-0.02, 1.02) * height)
            if random.random() < 0.25
            else int(random.gauss(cy, sy))
        )
        if y < int(80 * k) or any(a <= x <= b and c <= y <= e for a, c, b, e in exclude):
            continue
        size = random.choices(SIZES, weights=WEIGHTS)[0]
        if not pool:
            break
        text = pool.pop()
        roll = random.random()
        if roll < 0.45:
            tone = "light"
            alpha = random.randint(170, 255)
        elif roll < 0.7:
            tone = "dark"
            alpha = random.randint(170, 255)
        else:
            tone = "muted"
            alpha = random.randint(60, 150)
        items.append(
            {
                "text": text,
                "x": x,
                "y": y,
                "size": round(size * k, 2),
                "tone": tone,
                "still": alpha,
            }
        )
    if pool:
        raise SystemExit(f"{len(pool)} words were not placed")
    return items


def with_motion(
    items: list[dict[str, float | int | str]], k: float
) -> list[dict[str, float | int | str]]:
    rng = random.Random(11)
    out: list[dict[str, float | int | str]] = []
    for item in items:
        speed = rng.choice((1, 1, 2))
        out.append(
            {
                **item,
                "phase": round(rng.random(), 4),
                "speed": speed,
                "drift": round(rng.uniform(-14, 14) * k, 2),
                "peak": rng.randint(140, 255),
            }
        )
    return out


def emit(name: str, kind: str, width: int, height: int, words: list[dict[str, float | int | str]]) -> None:
    lines = [
        "import type { Layout } from './types'",
        "",
        f"export const {name}: Layout = {{",
        f"  kind: '{kind}',",
        f"  width: {width},",
        f"  height: {height},",
        "  words: [",
    ]
    for word in words:
        lines.append(
            "    {"
            f" text: '{word['text']}',"
            f" x: {word['x']},"
            f" y: {word['y']},"
            f" size: {word['size']},"
            f" tone: '{word['tone']}',"
            f" still: {word['still']},"
            f" peak: {word['peak']},"
            f" phase: {word['phase']},"
            f" speed: {word['speed']},"
            f" drift: {word['drift']} "
            "},"
        )
    lines.extend(["  ],", "}", ""])
    (OUT / f"{name}.ts").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    unique_words()
    OUT.mkdir(parents=True, exist_ok=True)
    desktop = with_motion(
        place(1920, 1080, 1130, 520, 260, 260, 1.8, ((0, 700, 780, 1080),)),
        1.8,
    )
    phone = with_motion(
        place(1080, 1440, 560, 760, 220, 380, 1.5, ((0, 100, 600, 370),)),
        1.5,
    )
    emit("desktopLayout", "desktop", 1920, 1080, desktop)
    emit("phoneLayout", "phone", 1080, 1440, phone)
    print(f"wrote {len(desktop)} desktop words and {len(phone)} phone words")


if __name__ == "__main__":
    main()
