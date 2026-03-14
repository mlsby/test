"""
Script to split a document image into overlapping chunks for OCR/transcription.
Since the indenture is rotated 90° CCW, we first rotate it, then split into
horizontal strips with overlap.
"""
from PIL import Image, ImageDraw, ImageFont
import sys
import os

def process_document(input_path, output_dir="chunks", rows=4, cols=2, overlap=0.15):
    """
    Rotate the image and split into overlapping grid chunks.
    overlap: fraction of overlap between adjacent chunks (0.15 = 15%)
    """
    os.makedirs(output_dir, exist_ok=True)

    # Load and rotate
    img = Image.open(input_path)
    print(f"Original size: {img.size}")

    # Rotate 90° clockwise to make text horizontal
    img_rotated = img.rotate(-90, expand=True)
    print(f"Rotated size: {img_rotated.size}")

    # Save the rotated full image
    img_rotated.save(os.path.join(output_dir, "full_rotated.jpg"), quality=95)
    print(f"Saved full rotated image")

    w, h = img_rotated.size

    # Calculate chunk sizes with overlap
    chunk_h = h // rows
    chunk_w = w // cols
    overlap_h = int(chunk_h * overlap)
    overlap_w = int(chunk_w * overlap)

    chunk_num = 0
    manifest = []

    for row in range(rows):
        for col in range(cols):
            # Calculate boundaries with overlap
            y_start = max(0, row * chunk_h - overlap_h)
            y_end = min(h, (row + 1) * chunk_h + overlap_h)
            x_start = max(0, col * chunk_w - overlap_w)
            x_end = min(w, (col + 1) * chunk_w + overlap_w)

            chunk = img_rotated.crop((x_start, y_start, x_end, y_end))

            chunk_name = f"chunk_r{row}_c{col}.jpg"
            chunk_path = os.path.join(output_dir, chunk_name)
            chunk.save(chunk_path, quality=95)

            manifest.append({
                "file": chunk_name,
                "row": row,
                "col": col,
                "bounds": (x_start, y_start, x_end, y_end),
                "size": chunk.size
            })

            print(f"Saved {chunk_name}: ({x_start},{y_start})-({x_end},{y_end}) = {chunk.size}")
            chunk_num += 1

    # Also create a version with grid overlay for reference
    img_grid = img_rotated.copy()
    draw = ImageDraw.Draw(img_grid)

    for row in range(1, rows):
        y = row * chunk_h
        draw.line([(0, y), (w, y)], fill="red", width=3)
    for col in range(1, cols):
        x = col * chunk_w
        draw.line([(x, 0), (x, h)], fill="red", width=3)

    # Label each cell
    for row in range(rows):
        for col in range(cols):
            x = col * chunk_w + 20
            y = row * chunk_h + 20
            draw.text((x, y), f"R{row}C{col}", fill="red")

    img_grid.save(os.path.join(output_dir, "grid_overlay.jpg"), quality=95)
    print(f"\nSaved grid overlay reference image")
    print(f"Total chunks: {chunk_num}")

    return manifest


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python chunk_image.py <image_path> [rows] [cols]")
        print("\nThis script rotates a sideways document and splits it into")
        print("overlapping chunks for easier reading/transcription.")
        sys.exit(1)

    input_path = sys.argv[1]
    rows = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 2

    manifest = process_document(input_path, rows=rows, cols=cols)
    print("\nChunk manifest:")
    for m in manifest:
        print(f"  {m['file']}: row={m['row']} col={m['col']} bounds={m['bounds']}")
