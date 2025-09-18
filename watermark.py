from PIL import Image, ImageDraw, ImageFont
import os

def apply_watermark(image_path, watermark_text, output_path, font_size, color, position):
    # 打开图像
    image = Image.open(image_path)
    draw = ImageDraw.Draw(image)

    # 加载字体
    font = ImageFont.load_default()  # 你可以选择更合适的字体
    if font_size:
        font = ImageFont.truetype("arial.ttf", font_size)

    # 获取图像尺寸
    width, height = image.size

    # 设置文本位置
    if position == "left":
        text_position = (10, height - 50)
    elif position == "center":
        text_position = (width // 2 - draw.textsize(watermark_text, font=font)[0] // 2, height // 2)
    elif position == "right":
        text_position = (width - draw.textsize(watermark_text, font=font)[0] - 10, height - 50)
    else:
        text_position = (10, height - 50)  # 默认左下角

    # 添加水印
    draw.text(text_position, watermark_text, font=font, fill=color)

    # 保存新的图像
    image.save(output_path)
