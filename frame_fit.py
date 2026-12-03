"""Calculate a crop for a print or catalog frame, in source pixel coordinates."""
import argparse
import math
from fractions import Fraction

def positive(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("Enter a positive whole number.")
    return number

def offset(value):
    number = float(value)
    if not math.isfinite(number) or not 0 <= number <= 1:
        raise argparse.ArgumentTypeError("Use a focal coordinate from 0 to 1.")
    return number

def crop_box(width, height, frame_ratio, focus):
    ratio = Fraction(frame_ratio)
    if ratio <= 0:
        raise ValueError("Frame ratio must be positive.")
    unit_w, unit_h = ratio.numerator, ratio.denominator
    units = min(width // unit_w, height // unit_h)
    if not units:
        raise ValueError("Source is too small for a whole-pixel crop of this exact ratio.")
    crop_w, crop_h = unit_w * units, unit_h * units
    x = max(0, min(width - crop_w, round(width * focus[0] - crop_w / 2)))
    y = max(0, min(height - crop_h, round(height * focus[1] - crop_h / 2)))
    return x, y, x + crop_w, y + crop_h

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("width", type=positive)
    parser.add_argument("height", type=positive)
    parser.add_argument("ratio", help="Width/height of the frame, e.g. 4/5.")
    parser.add_argument("--focus", nargs=2, type=offset, default=(.5, .5), metavar=("X","Y"))
    parser.add_argument("--print-width", type=positive, metavar="INCHES")
    args = parser.parse_args()
    try:
        left, top, right, bottom = crop_box(args.width, args.height, args.ratio, args.focus)
    except (ValueError, ZeroDivisionError) as exc:
        parser.error(str(exc))
    w, h = right - left, bottom - top
    print(f"Crop (left, top, right, bottom): {left}, {top}, {right}, {bottom}")
    print(f"Frame: {w} × {h} px; original area kept: {100 * w * h / (args.width * args.height):.1f}%")
    if args.print_width:
        print(f"At {args.print_width} inches wide: {w / args.print_width:.1f} pixels per inch")

if __name__ == "__main__":
    main()
