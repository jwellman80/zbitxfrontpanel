#!/usr/bin/env python3
"""
Convert PNG image to RGB565 format for TFT_eSPI
"""
from PIL import Image
import sys

def rgb888_to_rgb565(r, g, b):
    """Convert RGB888 to RGB565"""
    return ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)

def convert_image(input_file, output_file, target_width, target_height):
    """Convert PNG to RGB565 C array"""
    # Open and resize image
    img = Image.open(input_file)

    # Stretch image to exactly fill the target dimensions (no aspect ratio preservation)
    new_width = target_width
    new_height = target_height

    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
    img = img.convert('RGB')

    # Convert to RGB565
    pixels = list(img.getdata())
    rgb565_data = []

    for r, g, b in pixels:
        rgb565_data.append(rgb888_to_rgb565(r, g, b))

    # Generate C header file
    with open(output_file, 'w') as f:
        f.write("// Auto-generated image data\n")
        f.write(f"// Original file: {input_file}\n")
        f.write(f"// Size: {new_width}x{new_height}\n\n")
        f.write("#ifndef SPLASH_IMAGE_H\n")
        f.write("#define SPLASH_IMAGE_H\n\n")
        f.write("#include <stdint.h>\n\n")
        f.write(f"#define SPLASH_WIDTH {new_width}\n")
        f.write(f"#define SPLASH_HEIGHT {new_height}\n\n")
        f.write("const uint16_t splash_image[] PROGMEM = {\n")

        # Write data in rows of 12 values
        for i in range(0, len(rgb565_data), 12):
            row = rgb565_data[i:i+12]
            f.write("  " + ", ".join(f"0x{val:04X}" for val in row))
            if i + 12 < len(rgb565_data):
                f.write(",\n")
            else:
                f.write("\n")

        f.write("};\n\n")
        f.write("#endif // SPLASH_IMAGE_H\n")

    print(f"Converted {input_file} to {output_file}")
    print(f"Image size: {new_width}x{new_height}")
    print(f"Array size: {len(rgb565_data)} pixels ({len(rgb565_data) * 2} bytes)")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    else:
        input_file = "image.png"

    # Display is 480x320, scale image to fill entire display
    convert_image(input_file, "src/splash_image.h", 480, 320)
