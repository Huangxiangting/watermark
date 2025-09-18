import os
import sys
from PIL import Image
from utils import get_exif_date
from watermark import apply_watermark


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <image_path>")
        sys.exit(1)

    image_path = sys.argv[1]
    if not os.path.isfile(image_path):
        print(f"Error: The file '{image_path}' does not exist.")
        sys.exit(1)

    # 获取 EXIF 日期信息
    exif_date = get_exif_date(image_path)
    if not exif_date:
        print("Error: No valid EXIF date found.")
        sys.exit(1)

    # 用户输入设置
    font_size = int(input("Enter font size (e.g., 40): "))
    color = input("Enter font color (e.g., 'black', 'white'): ")
    position = input("Enter position (left, center, right): ")

    # 应用水印
    output_dir = os.path.join(os.path.dirname(image_path), os.path.basename(image_path).split('.')[0] + "_watermark")
    os.makedirs(output_dir, exist_ok=True)

    output_image_path = os.path.join(output_dir, f"watermarked_{os.path.basename(image_path)}")
    apply_watermark(image_path, str(exif_date), output_image_path, font_size, color, position)
    print(f"Watermarked image saved to: {output_image_path}")


if __name__ == "__main__":
    main()
