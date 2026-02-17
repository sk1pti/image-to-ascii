#!/usr/bin/env python3
"""Image to ASCII Art Converter."""

from PIL import Image, ImageOps
import argparse

CHAR_SETS = {
    "simple": " .:-=+*#%@",
    "detailed": " `.-':_,^=;><+!rc*/?z\}uwmP0XwbkK8O$&#QJDEg4V2RL17iI3eJTCftYhSqwpUaSHpLGn3v9y6xX2S0z5oMWN1C?7kBwf",
    "blocks": " ▖▗▚▞█",
    "detailed2": "█▓▒░▒▓█"
}

def resize_image(image: Image.Image, width: int) -> Image.Image:
    """Resize image maintaining aspect ratio."""
    aspect = image.height / image.width
    height = int(width * aspect * 0.55)  # 0.55 for character aspect ratio
    return image.resize((width, height))

def grayscale(image: Image.Image) -> Image.Image:
    """Convert to grayscale."""
    return ImageOps.grayscale(image)

def adjust_contrast(image: Image.Image, factor: float) -> Image.Image:
    """Adjust image contrast."""
    return ImageOps.autocontrast(image, cutoff=factor)

def image_to_ascii(image: Image.Image, char_set: str = "simple", invert: bool = False) -> str:
    """Convert image to ASCII."""
    chars = CHAR_SETS.get(char_set, CHAR_SETS["simple"])
    
    if invert:
        chars = chars[::-1]
    
    pixels = image.getdata()
    ascii_str = ""
    
    for i, pixel in enumerate(pixels):
        if isinstance(pixel, tuple):
            # Color mode - use luminance
            pixel = int(0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2])
        
        char_idx = int((pixel / 255) * (len(chars) - 1))
        ascii_str += chars[char_idx]
        
        if (i + 1) % image.width == 0:
            ascii_str += "\n"
    
    return ascii_str

def image_to_ascii_color(image: Image.Image, char_set: str = "simple", invert: bool = False) -> str:
    """Convert image to ASCII with color."""
    chars = CHAR_SETS.get(char_set, CHAR_SETS["simple"])
    
    if invert:
        chars = chars[::-1]
    
    pixels = image.getdata()
    ascii_str = ""
    
    for i, pixel in enumerate(pixels):
        if isinstance(pixel, tuple) and len(pixel) >= 3:
            # Color mode
            luminance = int(0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2])
            char_idx = int((luminance / 255) * (len(chars) - 1))
            char = chars[char_idx]
            r, g, b = pixel[:3]
            ascii_str += f"\033[38;2;{r};{g};{b}m{char}\033[0m"
        else:
            char_idx = int((pixel / 255) * (len(chars) - 1))
            ascii_str += chars[char_idx]
        
        if (i + 1) % image.width == 0:
            ascii_str += "\n"
    
    return ascii_str

def save_ascii(ascii_art: str, output: str):
    """Save ASCII art to file."""
    with open(output, 'w', encoding='utf-8') as f:
        f.write(ascii_art)
    print(f"✅ Saved to {output}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Image to ASCII Art")
    parser.add_argument("image", help="Input image file")
    parser.add_argument("--width", type=int, default=100, help="Output width")
    parser.add_argument("--contrast", type=float, default=0, help="Contrast (0-100)")
    parser.add_argument("--charset", choices=["simple", "detailed", "blocks", "detailed2"], default="simple")
    parser.add_argument("--color", action="store_true", help="Enable color output")
    parser.add_argument("--invert", action="store_true", help="Invert brightness")
    parser.add_argument("--output", "-o", help="Output file")
    parser.add_argument("--preview", action="store_true", help="Preview in terminal")
    
    args = parser.parse_args()
    
    try:
        # Open and process image
        image = Image.open(args.image)
        image = resize_image(image, args.width)
        image = grayscale(image)
        
        if args.contrast > 0:
            image = adjust_contrast(image, args.contrast)
        
        # Convert to ASCII
        if args.color:
            ascii_art = image_to_ascii_color(image, args.charset, args.invert)
        else:
            ascii_art = image_to_ascii(image, args.charset, args.invert)
        
        if args.preview:
            print("\033[?1049h\033[H")  # Alternate screen buffer
            print(ascii_art)
            input("\nPress Enter to continue...")
            print("\033[?1049l")  # Restore screen
        elif args.output:
            save_ascii(ascii_art, args.output)
        else:
            print(ascii_art)
    
    except FileNotFoundError:
        print(f"❌ File not found: {args.image}")
    except Exception as e:
        print(f"❌ Error: {e}")
