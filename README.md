# 海洋浮游动物图像智能识别系统

## 简介

基于YOLOv8和三段式图像增强的浮游动物识别系统，支持5类浮游动物的实时检测。

## 系统要求

- Python 3.8+
- 4GB以上内存
- Windows / Linux / macOS

## 支持类别

| 类别 | 拉丁名 | 生态意义 |
|:---|:---|:---|
| 纤毛虫 | Ciliates | 微食物网关键成员 |
| 桡足类幼体 | Copepod nauplii | 渔业资源指标（小目标） |
| 红色中缢虫 | Mesodinium spp. | 赤潮生物 |
| 有壳纤毛虫 | Tintinnids | 环境指示生物 |
| 放射虫 | Radiolaria | 古海洋学研究 |

## 快速开始

### Windows用户

1. 双击 `install.bat` 安装依赖
2. 双击 `start.bat` 启动系统
3. 浏览器访问 `http://localhost:7860`

### Linux/Mac用户

```bash
# 安装依赖
pip install -r requirements.txt

# 启动系统
python app.py
使用说明
1.点击上传图像或拖拽图像到上传区

2.可选调整置信度阈值（默认0.5）

3.点击识别，系统自动增强并检测

4.结果图像显示检测框和类别标签

常见问题
Q: 提示找不到 best.pt
A: 请确保模型文件 best.pt 与 app.py 在同一目录下。

Q: 端口被占用
A: 修改 app.py 中的端口号，将 7860 改为其他端口（如 7861、8080 等）。

引用
如使用本系统，请引用：

王旭海. 海洋浮游动物图像智能识别[D]. 山东科技大学, 2026.

许可证
本代码仅供学术研究使用。