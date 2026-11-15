import sys
from PIL import Image

CHARS = "@%#*+=-:. "  # от самого тёмного к самому светлому

def image_to_ascii(path, width=100, invert=True):
    img = Image.open(path).convert("L")  # оттенки серого
    w, h = img.size
    # символы примерно в два раза выше, чем широкие, поэтому высоту сжимаем
    height = int(h / w * width * 0.5)
    pixels = list(img.resize((width, height)).getdata())

    chars = CHARS[::-1] if invert else CHARS
    n = len(chars)
    lines = []
    for y in range(height):
        row = pixels[y * width:(y + 1) * width]
        lines.append("".join(chars[p * n // 256] for p in row))
    return "\n".join(lines)

if __name__ == "__main__":
    path = sys.argv[1]
    width = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    art = image_to_ascii(path, width)
    print(art)
    with open("ascii.txt", "w", encoding="utf-8") as f:
        f.write(art)