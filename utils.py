from PIL import Image
import piexif

def get_exif_date(image_path):
    try:
        # 获取 EXIF 数据
        exif_dict = piexif.load(image_path)
        # 获取拍摄时间字段（Exif.DateTime）
        if piexif.ImageIFD.DateTime in exif_dict['0th']:
            datetime = exif_dict['0th'][piexif.ImageIFD.DateTime]
            return datetime.split()[0]  # 只取年月日部分
        return "No Date"  # 如果没有日期，返回默认值
    except Exception as e:
        print(f"Error reading EXIF data: {e}")
        return "No Date"  # 如果读取失败，返回默认值
