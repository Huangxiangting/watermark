# Watermark Image Program

## 项目说明

这是一个命令行工具，用户可以将图片路径作为输入，程序将从图片的 EXIF 信息中提取拍摄时间，并作为水印添加到图片上。用户可以自定义水印的字体大小、颜色以及位置。

## 使用方法

1. 安装依赖：

   ```bash
   pip install -r requirements.txt
   ```

2. 执行命令：

   ```bash
   python main.py <image_path>
   ```

3. 用户将被要求输入：

   - 字体大小（例如：40）
   - 字体颜色（例如：'black', 'white'）
   - 水印位置（'left', 'center', 'right'）

4. 程序将生成带有水印的新图片，并将其保存在与原始图片相同的目录下的 `_watermark` 子目录中。

## 示例

```bash
$ python main.py /path/to/your/image.jpg
Enter font size (e.g., 40): 40
Enter font color (e.g., 'black', 'white'): black
Enter position (left, center, right): center
Watermarked image saved to: /path/to/your/image_watermark/watermarked_image.jpg
```

## 技术栈

- Python
- Pillow（图像处理）
- piexif（EXIF 数据提取）