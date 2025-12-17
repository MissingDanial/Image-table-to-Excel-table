## 项目说明：图片签到表转 Excel

这是一个基于 Python + Tesseract OCR 的小工具，用来将**纸质/拍照的签到表**批量识别并整理成 **Excel 表格数据**。

核心流程：

- 读取指定文件夹中的签到表图片  
- 使用 OpenCV 做简单预处理（灰度化 + 自适应二值化）  
- 使用 Tesseract OCR 识别其中的文字  
- 按「一行文本 ≈ 一条签到记录」解析  
- 整理为结构化数据后导出为 `Excel` 文件

---

## 环境与依赖

### 1. Python 版本

推荐使用 **Python 3.9+**。

### 2. 安装 Python 依赖

在项目根目录执行：

```bash
pip install -r requirements.txt
```

### 3. 安装 Tesseract-OCR

本项目依赖 Tesseract OCR 引擎来做文字识别。

- Windows 用户可搜索并下载安装 “Tesseract-OCR Windows 安装包”，一般默认路径为：
  - `C:\Program Files\Tesseract-OCR\tesseract.exe`
- 安装好后，建议：
  - 要么将 `tesseract.exe` 所在目录加入系统环境变量 `PATH`
  - 要么在 `main.py` 中配置 `tesseract_cmd` 的绝对路径

> 如果你已经把 Tesseract 加入了 `PATH`，可以把代码里的 `tesseract_cmd` 设置为 `None`。

---

## 使用方法

### 1. 准备签到图片

在项目根目录下创建一个用于存放签到表照片的文件夹，例如：

- `photos/`

支持的图片格式包括：`.jpg`、`.jpeg`、`.png`、`.bmp`、`.tif` 等。

将所有待识别的签到表图片放入该文件夹中。

### 2. 检查并修改配置（如有需要）

打开 `main.py`，在 `main()` 函数中可以看到核心配置：

- `image_folder`：存放签到表图片的文件夹路径（默认 `photos`）
- `tesseract_cmd`：Tesseract 可执行文件路径
- `output_excel`：输出 Excel 文件路径（默认 `output/signin.xlsx`）

示例：

```python
image_folder = "photos"  # 存放签到照片的文件夹

# 如果已配置到系统 PATH，可设为 None
tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

output_excel = "output/signin.xlsx"
```

根据你的实际安装路径/目录名称进行修改即可。

### 3. 运行脚本

在项目根目录执行：

```bash
python main.py
```

程序会：

- 扫描 `image_folder` 目录下所有支持的图片文件  
- 逐张做 OCR 识别并解析为多列字段  
- 汇总所有记录后，导出为一个 Excel 文件：
  - 默认输出路径：`output/signin.xlsx`

终端会输出处理进度以及最终 Excel 文件的保存路径。

---

## 识别与解析逻辑（简要说明）

- **预处理**：  
  使用 OpenCV 将图片灰度化，并做自适应阈值二值化，增强文本对比度，提升 OCR 效果。

- **文字识别**：  
  使用 `pytesseract` 调用 Tesseract，对整张图进行文字识别（`--psm 6` 模式，适合规则排版的文本/表格）。

- **文本解析**：  
  - 默认假设每一行文本对应一条签到记录  
  - 按空白字符拆分行内字段（如：姓名、编号、电话、部门、时间等）  
  - 过滤掉过短/疑似噪声的行

- **结构化为表格**：  
  - 默认最多保留 5 列字段：`姓名`、`编号`、`电话`、`部门`、`签到时间`  
  - 不足列数自动用空字符串补齐  
  - 使用 `pandas` 生成 DataFrame 并导出 Excel

> 不同单位/场景的签到表格式可能会有差异，如有需要，你可以在 `parse_signin_text_to_rows` 和 `normalize_rows` 函数中定制更精细的解析规则。

---

## 常见问题

### 1. 识别结果很乱/不准怎么办？

- 尽量使用**拍摄清晰、无遮挡、光线均匀**的照片  
- 尽量保证**文字方向为水平**，不要倾斜太多  
- 如有条件，优先从**扫描件**而不是拍照图片进行识别  
- 可根据你的签到表样式进一步调整预处理参数和解析逻辑

### 2. 提示找不到 `tesseract.exe`

- 检查是否正确安装 Tesseract-OCR  
- 检查 `tesseract_cmd` 是否填写了正确的绝对路径  
- 或者确认已经将安装目录加入了系统 `PATH` 环境变量

---

## 推送到 GitHub 仓库

你可以将本项目推送到 GitHub 仓库  
`https://github.com/MissingDanial/Image-table-to-Excel-table.git`。

在项目根目录（本地）依次执行以下命令：

```bash
git init
git add .
git commit -m "Init: image table to Excel tool"

git branch -M main
git remote add origin https://github.com/MissingDanial/Image-table-to-Excel-table.git
git push -u origin main
```

> 如果该远程仓库已经存在历史记录，可以根据需要先 `git pull` 或在 GitHub 上确认仓库是空仓（当前仓库显示为空仓，参考：`https://github.com/MissingDanial/Image-table-to-Excel-table`）。

推送成功后，你就可以在 GitHub 上看到完整的项目代码与说明文档。


