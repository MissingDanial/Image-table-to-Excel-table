## 项目说明：图片签到表转 Excel

这是一个基于 Python + Tesseract OCR 的小工具，用来将**纸质/拍照的签到表**批量识别并整理成 **Excel 表格数据**。

核心流程：

- 读取指定文件夹中的签到表图片  
- 使用 OpenCV 做简单预处理（灰度化 + 自适应二值化）  
- 使用 Tesseract OCR 识别其中的文字   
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

### 3. 运行脚本

程序会：

- 扫描 `image_folder` 目录下所有支持的图片文件  
- 逐张做 OCR 识别并解析为多列字段  
- 汇总所有记录后，导出为一个 Excel 文件：
  - 默认输出路径：`output/signin.xlsx`

终端会输出处理进度以及最终 Excel 文件的保存路径。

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


