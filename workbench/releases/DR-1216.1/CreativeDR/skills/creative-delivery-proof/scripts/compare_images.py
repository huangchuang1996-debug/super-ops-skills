"""Check exact visible pixel differences outside authorized rectangles."""

import argparse
import json

from PIL import Image, ImageChops, ImageDraw, ImageOps


def read_image(path):
    with Image.open(path) as image:
        image = ImageOps.exif_transpose(image)
        return image.convert("RGBA"), image.info.get("icc_profile")


def compare(base, output, allowed):
    before, before_profile = read_image(base)
    after, after_profile = read_image(output)
    if before.size != after.size:
        return {"status": "different_dimensions", "base": before.size, "output": after.size}

    width, height = before.size
    for left, top, right, bottom in allowed:
        if not 0 <= left < right <= width or not 0 <= top < bottom <= height:
            raise ValueError("Allowed rectangle falls outside the displayed canvas")

    diff = ImageChops.difference(before, after)
    changed = diff.split()[0]
    for channel in diff.split()[1:]:
        changed = ImageChops.lighter(changed, channel)
    original_bbox = changed.getbbox()
    mask = ImageDraw.Draw(changed)
    for left, top, right, bottom in allowed:
        mask.rectangle((left, top, right - 1, bottom - 1), fill=0)
    outside_bbox = changed.getbbox()
    color_profiles_equal = before_profile == after_profile
    return {
        "status": "exact_in_checked_region" if not outside_bbox and color_profiles_equal else "review",
        "size": before.size,
        "color_profile_bytes_equal": color_profiles_equal,
        "any_pixel_change_bounds": original_bbox,
        "outside_allowed_change_bounds": outside_bbox,
        "outside_allowed_changed_pixels": sum(changed.histogram()[1:]),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base")
    parser.add_argument("output")
    parser.add_argument("--allow-change", action="append", nargs=4, type=int, default=[])
    args = parser.parse_args()
    try:
        result = compare(args.base, args.output, args.allow_change)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(0 if result["status"] == "exact_in_checked_region" else 1)
