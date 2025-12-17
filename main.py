import os
from pathlib import Path
from typing import List, Tuple

import cv2
import numpy as np
from PIL import Image
import pytesseract
import pandas as pd


def configure_tesseract(tesseract_path: str | None = None):
    """
    在 Windows 上手动指定 tesseract.exe 路径（如果已经配置到环境变量可以不设置）。
    例如：r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
    """
    if tesseract_path:
        pytesseract.pytesseract.tesseract_cmd = tesseract_path


def load_images_from_folder(folder: str) -> List[Path]:
    exts = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff"}
    folder_path = Path(folder)
    images = [p for p in folder_path.iterdir() if p.suffix.lower() in exts]
    return sorted(images)


def preprocess_image(image_path: Path) -> np.ndarray:
    """读取并预处理图片：灰度化 + 二值化，提高 OCR 效果"""
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"无法读取图片: {image_path}")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # 自适应阈值二值化
    thr = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 35, 11
    )
    return thr


def ocr_table_text(img_bin: np.ndarray, lang: str = "chi_sim+eng") -> str:
    """
    使用 Tesseract 做简单表格文字识别。
    注意：这是“整页文字识别”，不是严格的表格结构识别。
    """
    pil_img = Image.fromarray(img_bin)
    config = "--psm 6"  # 假设是统一对齐的文本块（类似表格）
    text = pytesseract.image_to_string(pil_img, lang=lang, config=config)
    return text


def parse_signin_text_to_rows(text: str) -> List[List[str]]:
    """
    将 OCR 出来的多行文本，按“每一行一个人”做简单拆分。
    你可以根据自己签到表的真实格式进一步定制解析逻辑。
    """
    rows: List[List[str]] = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        # 用空白分隔成若干字段
        parts = line.split()
        # 过滤掉太短的行（一般是噪声）
        if len(parts) < 2:
            continue
        rows.append(parts)
    return rows


def normalize_rows(rows: List[List[str]], max_cols: int = 5) -> Tuple[List[str], List[List[str]]]:
    """
    将不规则的行补齐为固定列数，生成 DataFrame 需要的表头和行数据。
    默认假设签到表大概是：姓名、工号/学号、电话、部门、签到时间 等结构。
    """
    headers = ["姓名", "编号", "电话", "部门", "签到时间"][:max_cols]
    norm_rows: List[List[str]] = []
    for r in rows:
        r = r[:max_cols]
        if len(r) < max_cols:
            r = r + [""] * (max_cols - len(r))
        norm_rows.append(r)
    return headers, norm_rows


def export_to_excel(all_rows: List[List[str]], excel_path: str):
    if not all_rows:
        print("没有识别到任何有效签到数据，未生成 Excel。")
        return
    headers, norm_rows = normalize_rows(all_rows)
    df = pd.DataFrame(norm_rows, columns=headers)
    excel_file = Path(excel_path)
    excel_file.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(excel_file, index=False)
    print(f"已保存 Excel 文件到: {excel_file}")


def process_signin_folder(
    image_folder: str,
    excel_output: str = "output/signin.xlsx",
    tesseract_path: str | None = None,
):
    """
    将一个文件夹内的所有签到照片，批量转为 Excel 表格数据。
    """
    configure_tesseract(tesseract_path)

    images = load_images_from_folder(image_folder)
    if not images:
        print(f"目录中没有找到图片文件: {image_folder}")
        return

    all_rows: List[List[str]] = []
    for img_path in images:
        print(f"正在识别图片: {img_path}")
        try:
            img_bin = preprocess_image(img_path)
            text = ocr_table_text(img_bin)
            rows = parse_signin_text_to_rows(text)
            all_rows.extend(rows)
        except Exception as e:
            print(f"处理 {img_path} 时出错: {e}")

    export_to_excel(all_rows, excel_output)


def main():
    """
    使用说明（请根据自己环境修改）：
    1. 安装依赖（在项目目录下）：
       pip install -r requirements.txt
    2. 安装 Tesseract-OCR（Windows）并记住安装路径，例如：
       C:\\Program Files\\Tesseract-OCR\\tesseract.exe
    3. 准备一个文件夹，把所有签到表照片放进去，比如：photos/
    4. 修改下面的 image_folder 和 tesseract_cmd 路径，然后运行：
       python main.py
    """
    # TODO: 根据实际情况修改
    image_folder = "photos"  # 存放签到照片的文件夹

    # 如果已配置到系统 PATH，可设为 None
    tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

    output_excel = "output/signin.xlsx"

    process_signin_folder(
        image_folder=image_folder,
        excel_output=output_excel,
        tesseract_path=tesseract_cmd,
    )


if __name__ == "__main__":
    main()


