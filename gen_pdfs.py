import os
from PIL import Image, ImageDraw, ImageFont

os.makedirs("test_pdfs", exist_ok=True)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 28)
except Exception:
    font = ImageFont.load_default()

for i in range(1, 6):
    pages = []
    for p in range(1, 3):
        img = Image.new("RGB", (1240, 1754), "white")
        draw = ImageDraw.Draw(img)
        lines = [
            f"INVOICE #{1000 + i} - Page {p}",
            f"Date: 2026-12-{10 + i}",
            "Vendor: CloudTech Services GmbH",
            "Client: Archive Demo User",
            f"Total amount: {250 * i}.00 EUR",
            "Description: Annual server maintenance and software license.",
            "Status: Paid via bank transfer. Reference ID: DOC-2026-TEST.",
        ] * 4
        y = 80
        for line in lines:
            draw.text((80, y), line, fill="black", font=font)
            y += 45
        pages.append(img)
    pages[0].save(f"test_pdfs/invoice_{i}.pdf", save_all=True, append_images=pages[1:])
print("OK: created 5 two-page scanned PDFs")
