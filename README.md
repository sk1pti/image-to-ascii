# 🎨 Image to ASCII Art

Convert images to ASCII art.

## Features

- Convert any image to ASCII
- Adjust width and contrast
- Color output (ANSI)
- Save to file
- Multiple character sets

## Installation

```bash
git clone https://github.com/username/img2ascii.git
cd img2ascii
pip install -r requirements.txt
```

## Usage

```bash
# Basic conversion
python img2ascii.py image.jpg

# Custom width
python img2ascii.py image.png --width 100

# Color output (terminal support)
python img2ascii.py image.jpg --color

# Invert characters
python img2ascii.py image.jpg --invert

# Save to file
python img2ascii.py image.jpg --output ascii.txt

# High contrast
python img2ascii.py image.jpg --contrast 2.0

# Different character sets
python img2ascii.py image.jpg --charset simple
python img2ascii.py image.jpg --charset blocks
```

## Options

```
--width     Output width (default: 100)
--contrast  Contrast adjustment (0.1-3.0)
--charset   Character set (simple, blocks, detailed)
--color     Enable color output
--invert    Invert brightness
--output    Output file
--preview   Preview in terminal
```
