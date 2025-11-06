#!/usr/bin/env python3
"""
Create a new parking lot app icon with cyberpunk theme
Generates a 1024x1024 icon with P letter and car
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_parking_icon():
    # Create a 1024x1024 image with dark background
    size = 1024
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Background - rounded rectangle with dark blue/teal gradient effect
    margin = 40
    radius = 120
    
    # Draw outer glow (cyan)
    for i in range(20, 0, -1):
        alpha = int(255 * (i / 20) * 0.3)
        draw.rounded_rectangle(
            [margin - i, margin - i, size - margin + i, size - margin + i],
            radius=radius + i,
            fill=(0, 255, 255, alpha)
        )
    
    # Main rounded rectangle background (dark blue-black)
    draw.rounded_rectangle(
        [margin, margin, size - margin, size - margin],
        radius=radius,
        fill=(10, 27, 42, 255)  # #0A1B2A
    )
    
    # Inner border (bright cyan)
    border_width = 12
    draw.rounded_rectangle(
        [margin + 10, margin + 10, size - margin - 10, size - margin - 10],
        radius=radius - 10,
        outline=(0, 255, 255, 255),
        width=border_width
    )
    
    # Draw large "P" letter
    try:
        # Try to use a bold system font
        font_size = 480
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
    except:
        font = ImageFont.load_default()
    
    # P letter position (upper portion)
    p_text = "P"
    
    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), p_text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    
    # Position P in upper-middle area
    p_x = (size - text_width) // 2
    p_y = 140
    
    # Draw P with gradient effect (cyan to white)
    draw.text((p_x, p_y), p_text, fill=(0, 255, 255, 255), font=font)
    
    # Draw car silhouette below P
    car_y_base = 600
    car_width = 400
    car_height = 180
    car_x = (size - car_width) // 2
    
    # Car body (rounded rectangle)
    car_body_height = 120
    draw.rounded_rectangle(
        [car_x, car_y_base - car_body_height, car_x + car_width, car_y_base],
        radius=40,
        fill=(0, 149, 255, 255)  # Bright blue #0095FF
    )
    
    # Car roof (smaller rounded rectangle)
    roof_width = 250
    roof_height = 80
    roof_x = car_x + (car_width - roof_width) // 2
    draw.rounded_rectangle(
        [roof_x, car_y_base - car_body_height - roof_height + 20,
         roof_x + roof_width, car_y_base - car_body_height + 20],
        radius=30,
        fill=(0, 149, 255, 255)
    )
    
    # Car windows (dark)
    window_margin = 15
    draw.rounded_rectangle(
        [roof_x + window_margin, car_y_base - car_body_height - roof_height + 35,
         roof_x + roof_width - window_margin, car_y_base - car_body_height + 10],
        radius=20,
        fill=(10, 27, 42, 200)
    )
    
    # Wheels (circles)
    wheel_radius = 50
    wheel_y = car_y_base - 20
    wheel_color = (50, 60, 70, 255)
    wheel_rim_color = (180, 180, 180, 255)
    
    # Left wheel
    left_wheel_x = car_x + 80
    draw.ellipse(
        [left_wheel_x - wheel_radius, wheel_y - wheel_radius,
         left_wheel_x + wheel_radius, wheel_y + wheel_radius],
        fill=wheel_color
    )
    draw.ellipse(
        [left_wheel_x - 30, wheel_y - 30,
         left_wheel_x + 30, wheel_y + 30],
        fill=wheel_rim_color
    )
    
    # Right wheel
    right_wheel_x = car_x + car_width - 80
    draw.ellipse(
        [right_wheel_x - wheel_radius, wheel_y - wheel_radius,
         right_wheel_x + wheel_radius, wheel_y + wheel_radius],
        fill=wheel_color
    )
    draw.ellipse(
        [right_wheel_x - 30, wheel_y - 30,
         right_wheel_x + 30, wheel_y + 30],
        fill=wheel_rim_color
    )
    
    # Ground line (white)
    ground_y = car_y_base + 20
    draw.line(
        [car_x - 50, ground_y, car_x + car_width + 50, ground_y],
        fill=(255, 255, 255, 255),
        width=8
    )
    
    return img

def create_icns_from_png(png_path, icns_path):
    """Convert PNG to ICNS using sips (macOS tool)"""
    import subprocess
    
    # Create iconset directory
    iconset_dir = png_path.replace('.png', '.iconset')
    os.makedirs(iconset_dir, exist_ok=True)
    
    # Generate different sizes
    sizes = [16, 32, 64, 128, 256, 512, 1024]
    
    img = Image.open(png_path)
    
    for size in sizes:
        # Standard resolution
        resized = img.resize((size, size), Image.Resampling.LANCZOS)
        resized.save(f"{iconset_dir}/icon_{size}x{size}.png")
        
        # Retina resolution (2x)
        if size <= 512:
            resized_2x = img.resize((size * 2, size * 2), Image.Resampling.LANCZOS)
            resized_2x.save(f"{iconset_dir}/icon_{size}x{size}@2x.png")
    
    # Convert iconset to icns using macOS iconutil
    try:
        subprocess.run(['iconutil', '-c', 'icns', iconset_dir, '-o', icns_path], check=True)
        print(f"✅ Created {icns_path}")
        
        # Clean up iconset directory
        import shutil
        shutil.rmtree(iconset_dir)
        
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating icns: {e}")
        return False

if __name__ == "__main__":
    print("🎨 Creating new parking lot app icon...")
    
    # Generate the icon
    icon_img = create_parking_icon()
    
    # Save as PNG
    png_path = "app_icon_new.png"
    icon_img.save(png_path, "PNG")
    print(f"✅ Created {png_path}")
    
    # Convert to ICNS
    icns_path = "app_icon.icns"
    if create_icns_from_png(png_path, icns_path):
        print(f"✅ Icon creation complete!")
        print(f"\n📦 To use this icon:")
        print(f"   1. Icon saved as: {icns_path}")
        print(f"   2. Rebuild app: ./build-app.sh")
        print(f"   3. Or manually update: dist/Parking Lot Manager.app/Contents/Resources/")
    else:
        print("⚠️  Could not create .icns file. You can use app_icon_new.png manually.")
