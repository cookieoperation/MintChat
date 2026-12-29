#!/usr/bin/env python3
"""Rasterize the Sandridge Chat SVG into a Flutter-compatible PNG asset."""
from pathlib import Path
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "assets" / "logo" / "img" / "Sandridge_Chat.svg"
destination = ROOT / "assets" / "logo" / "img" / "sandridge_chat.png"

if not source.is_file():
    raise SystemExit(f"Missing Sandridge Chat logo: {source}")

cairosvg.svg2png(
    url=str(source),
    write_to=str(destination),
    output_width=512,
    output_height=512,
)
print(f"Created {destination}")
