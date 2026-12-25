#!/usr/bin/env python3
"""Create a multi-size Windows ICO file from an image, preserving transparency."""

import argparse
from pathlib import Path

from PIL import Image


def make_icon(source_path: Path, output_path: Path) -> None:
    with Image.open(source_path) as source:
        image = source.convert("RGBA")

    alpha = image.getchannel("A")
    bounds = alpha.point(lambda value: 255 if value > 8 else 0).getbbox()
    if bounds:
        image = image.crop(bounds)

    width, height = image.size
    side = max(width, height)
    margin = max(1, round(side * 0.08))
    canvas_size = side + margin * 2

    canvas = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    canvas.alpha_composite(
        image,
        ((canvas_size - width) // 2, (canvas_size - height) // 2),
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    icon = canvas.resize((256, 256), Image.Resampling.LANCZOS)
    icon.save(
        output_path,
        format="ICO",
        sizes=[(16, 16), (24, 24), (32, 32), (48, 48),
               (64, 64), (128, 128), (256, 256)],
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create a Windows ICO from a PNG or other Pillow image."
    )
    parser.add_argument("input", type=Path, help="Input image")
    parser.add_argument("output", type=Path, help="Output ICO file")
    args = parser.parse_args()

    make_icon(args.input, args.output)
    print(f"Created {args.output}")


if __name__ == "__main__":
    main()
