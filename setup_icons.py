"""
ضع logo_app.png و logo.png في نفس مجلد هذا السكريبت ثم شغّله.
يحتاج: pip install Pillow
"""
from PIL import Image
import shutil
import os

BASE = os.path.dirname(os.path.abspath(__file__))
RES  = os.path.join(BASE, "app", "src", "main", "res")

# أحجام الأيقونة لكل كثافة
ICON_SIZES = {
    "mipmap-mdpi":    48,
    "mipmap-hdpi":    72,
    "mipmap-xhdpi":   96,
    "mipmap-xxhdpi":  144,
    "mipmap-xxxhdpi": 192,
}

def resize_icon(src, dst, size):
    img = Image.open(src).convert("RGBA")
    img = img.resize((size, size), Image.LANCZOS)
    img.save(dst, "PNG")
    print(f"  → {dst} ({size}x{size})")

def copy_logo(src, dst):
    shutil.copy2(src, dst)
    print(f"  → {dst}")

# --- logo_app.png (أيقونة التطبيق) ---
logo_app_src = os.path.join(BASE, "logo_app.png")
if os.path.exists(logo_app_src):
    print("[1] نسخ وتحجيم logo_app.png للأيقونات ...")
    for folder, size in ICON_SIZES.items():
        dst = os.path.join(RES, folder, "logo_app.png")
        resize_icon(logo_app_src, dst, size)
else:
    print("[!] logo_app.png غير موجود — ضعها بجانب هذا السكريبت")

# --- logo.png (شاشة السبلاش) ---
logo_src = os.path.join(BASE, "logo.png")
if os.path.exists(logo_src):
    print("[2] نسخ logo.png لشاشة السبلاش ...")
    dst = os.path.join(RES, "drawable-nodpi", "logo.png")
    copy_logo(logo_src, dst)
else:
    print("[!] logo.png غير موجود — ضعها بجانب هذا السكريبت")

print("\nاكتمل! افتح المشروع في Android Studio.")
