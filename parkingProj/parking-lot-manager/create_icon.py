"""
Create a simple icon for the macOS application
This creates a basic PNG that can be converted to .icns format
"""
import tkinter as tk
from tkinter import Canvas
from PIL import Image, ImageDraw, ImageFont
import sys

def create_app_icon():
    """Create a parking lot icon"""
    size = 1024  # macOS requires high resolution
    
    # Create image
    img = Image.new('RGB', (size, size), color='#0A1B2A')  # Dark background
    draw = ImageDraw.Draw(img)
    
    # Draw parking symbol background
    margin = 100
    draw.rectangle(
        [margin, margin, size-margin, size-margin],
        fill='#1A2F3A',
        outline='#00FFFF',
        width=20
    )
    
    # Draw P symbol
    center_x = size // 2
    center_y = size // 2
    
    # Try to use a font, fallback to default if not available
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 600)
    except:
        font = ImageFont.load_default()
    
    # Draw "P" for Parking
    text = "P"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    text_x = center_x - text_width // 2
    text_y = center_y - text_height // 2 - 50
    
    draw.text((text_x, text_y), text, fill='#00FFFF', font=font)
    
    # Draw car icon below
    car_y = center_y + 150
    car_width = 400
    car_height = 200
    car_x = center_x - car_width // 2
    
    # Car body
    draw.rectangle(
        [car_x, car_y, car_x + car_width, car_y + car_height],
        fill='#00FF00',
        outline='#00FFFF',
        width=8
    )
    
    # Wheels
    wheel_radius = 40
    wheel_y = car_y + car_height - 20
    draw.ellipse(
        [car_x + 60 - wheel_radius, wheel_y - wheel_radius,
         car_x + 60 + wheel_radius, wheel_y + wheel_radius],
        fill='#333333',
        outline='#00FFFF',
        width=5
    )
    draw.ellipse(
        [car_x + car_width - 60 - wheel_radius, wheel_y - wheel_radius,
         car_x + car_width - 60 + wheel_radius, wheel_y + wheel_radius],
        fill='#333333',
        outline='#00FFFF',
        width=5
    )
    
    # Save as PNG first
    img.save('app_icon.png')
    print("✓ Created app_icon.png")
    
    # Create multiple sizes for .icns
    sizes = [16, 32, 64, 128, 256, 512, 1024]
    for s in sizes:
        resized = img.resize((s, s), Image.Resampling.LANCZOS)
        resized.save(f'app_icon_{s}.png')
    
    print("✓ Created icon files at multiple sizes")
    print("\nTo create .icns file, run:")
    print("  mkdir app_icon.iconset")
    print("  sips -z 16 16     app_icon.png --out app_icon.iconset/icon_16x16.png")
    print("  sips -z 32 32     app_icon.png --out app_icon.iconset/icon_16x16@2x.png")
    print("  sips -z 32 32     app_icon.png --out app_icon.iconset/icon_32x32.png")
    print("  sips -z 64 64     app_icon.png --out app_icon.iconset/icon_32x32@2x.png")
    print("  sips -z 128 128   app_icon.png --out app_icon.iconset/icon_128x128.png")
    print("  sips -z 256 256   app_icon.png --out app_icon.iconset/icon_128x128@2x.png")
    print("  sips -z 256 256   app_icon.png --out app_icon.iconset/icon_256x256.png")
    print("  sips -z 512 512   app_icon.png --out app_icon.iconset/icon_256x256@2x.png")
    print("  sips -z 512 512   app_icon.png --out app_icon.iconset/icon_512x512.png")
    print("  sips -z 1024 1024 app_icon.png --out app_icon.iconset/icon_512x512@2x.png")
    print("  iconutil -c icns app_icon.iconset")
    print("  rm -rf app_icon.iconset")

if __name__ == "__main__":
    try:
        create_app_icon()
    except ImportError:
        print("PIL (Pillow) is required. Installing...")
        import subprocess
        subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])
        create_app_icon()
