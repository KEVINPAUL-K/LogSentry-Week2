"""Render a terminal-style image of the actual Week 2 detector output."""
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent
result = subprocess.run([sys.executable, 'week2.py'], cwd=root, capture_output=True,
                        text=True, check=True)
font_path = Path('C:/Windows/Fonts/consola.ttf')
font = ImageFont.truetype(str(font_path), 22) if font_path.exists() else ImageFont.load_default()
lines = ['> python week2.py', '', *result.stdout.splitlines()]
image = Image.new('RGB', (1200, 110 + len(lines) * 32), '#101827')
draw = ImageDraw.Draw(image)
draw.text((35, 20), 'LogSentry - Week 2 detection demo', font=font, fill='#60d5ff')
for i, line in enumerate(lines):
    draw.text((35, 70 + i * 32), line, font=font, fill='#e6edf7')
image.save(root / '03-week2-detection.png')
