import argparse

from PIL import Image
import pillow_heif


def convert_heic_to_jpeg(input_path, output_path):
    # Enable HEIC/HEIF support
    pillow_heif.register_heif_opener()

    # Open the HEIC image
    image = Image.open(input_path)

    # Convert to JPEG
    image.convert("RGB").save(output_path, "JPEG", quality=95)

    print(f"Image successfully converted: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Convert a HEIC image to JPEG."
    )

    parser.add_argument(
        "input",
        help="Path to the input HEIC image"
    )

    parser.add_argument(
        "output",
        help="Path to the output JPEG file"
    )

    args = parser.parse_args()

    convert_heic_to_jpeg(args.input, args.output)


if __name__ == "__main__":
    main()

