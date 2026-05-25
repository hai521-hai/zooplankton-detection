# app.py - 浮游动物图像智能识别系统
import gradio as gr
import cv2
import numpy as np
from ultralytics import YOLO
import os
from image_enhancer import ThreeLevelEnhancer

# ========== 配置 ==========
# 使用三级增强模型（95轮）
MODEL_PATH = r'runs/detect/yolov8n_threelevel_continue/weights/best.pt'

# 类别名称
CLASS_NAMES = ['Ciliates', 'Copepod_nauplii', 'Mesodinium_spp', 'Tintinnids', 'Radiolaria']

# 类别颜色（BGR格式）
CLASS_COLORS = [
    (255, 0, 0),  # 红色 - Ciliates
    (0, 255, 0),  # 绿色 - Copepod_nauplii
    (0, 0, 255),  # 蓝色 - Mesodinium_spp
    (255, 255, 0),  # 青色 - Tintinnids
    (255, 0, 255)  # 紫色 - Radiolaria
]

# ========== 加载模型 ==========
print("=" * 60)
print("🌊 浮游动物图像智能识别系统")
print("=" * 60)

if not os.path.exists(MODEL_PATH):
    print(f"❌ 模型不存在: {MODEL_PATH}")
    print("请确认三级增强模型已训练完成")
    exit()

print(f"📦 加载模型: {MODEL_PATH}")
model = YOLO(MODEL_PATH)

print(f"📊 模型类别数: {len(CLASS_NAMES)}")
print(f"📊 类别: {', '.join(CLASS_NAMES)}")

# ========== 初始化增强器 ==========
enhancer = ThreeLevelEnhancer(enable_level3=False)


# ========== 识别函数 ==========
def predict(image, confidence_threshold=0.5, iou_threshold=0.45, apply_enhancement=True):
    """
    图像识别主函数
    """
    if image is None:
        return None, "请上传图像"

    # 1. 图像增强（可选）
    if apply_enhancement:
        enhanced = enhancer.enhance(image)
        enhancement_status = "已应用"
    else:
        enhanced = image.copy()
        enhancement_status = "未应用"

    # 2. 模型推理
    results = model(enhanced, conf=confidence_threshold, iou=iou_threshold, imgsz=320)[0]

    # 3. 绘制结果
    output = enhanced.copy()
    detections = []

    if results.boxes is not None:
        for box in results.boxes:
            # 获取坐标
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            # 获取置信度和类别
            conf = float(box.conf[0])
            cls = int(box.cls[0])

            # 绘制边界框
            color = CLASS_COLORS[cls % len(CLASS_COLORS)]
            cv2.rectangle(output, (x1, y1), (x2, y2), color, 3)

            # 绘制标签
            label = f"{CLASS_NAMES[cls]}: {conf:.2f}"
            (label_w, label_h), baseline = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(output, (x1, y1 - label_h - 5), (x1 + label_w, y1), color, -1)
            cv2.putText(output, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

            # 记录检测结果
            detections.append({
                '类别': CLASS_NAMES[cls],
                '置信度': f'{conf:.2f}',
                '位置': f'({x1},{y1},{x2},{y2})'
            })

    # 4. 生成结果文本
    if detections:
        result_text = f"🔍 检测到 {len(detections)} 个目标\n"
        result_text += "─" * 30 + "\n"
        for i, det in enumerate(detections, 1):
            result_text += f"{i}. {det['类别']} (置信度: {det['置信度']})\n"
        result_text += "─" * 30 + "\n"
        result_text += f"✨ 增强状态: {enhancement_status}\n"
        result_text += f"⚙️ 置信度阈值: {confidence_threshold}\n"
    else:
        result_text = f"⚠️ 未检测到目标\n\n✨ 增强状态: {enhancement_status}\n⚙️ 置信度阈值: {confidence_threshold}"

    return output, result_text


# ========== 创建Gradio界面 ==========
demo = gr.Interface(
    fn=predict,
    inputs=[
        gr.Image(label="📸 上传浮游动物图像", type="numpy"),
        gr.Slider(minimum=0.1, maximum=0.9, value=0.5, step=0.05, label="🎯 置信度阈值"),
        gr.Slider(minimum=0.2, maximum=0.7, value=0.45, step=0.05, label="🔗 IoU阈值"),
        gr.Checkbox(label="✨ 应用图像增强", value=True)
    ],
    outputs=[
        gr.Image(label="🏷️ 识别结果", type="numpy"),
        gr.Textbox(label="📋 检测信息", lines=12)
    ],
    title="🌊 海洋浮游动物图像智能识别系统",
    description="""
    ### 🎯 系统特点
    - **模型**: YOLOv8n + 三级图像增强 (mAP50=0.9852)
    - **增强方法**: 选择性去模糊 + CLAHE对比度增强
    - **支持类别**: 5类浮游动物

    ### 📖 使用方法
    1. 点击"上传图像"选择图片
    2. 可选调整置信度阈值（默认0.5）
    3. 可选开启/关闭图像增强
    4. 点击"Submit"开始识别

    ### 🔬 类别说明
    - **Ciliates**: 纤毛虫 (928张)
    - **Copepod_nauplii**: 桡足类幼体 (94张) - 小目标
    - **Mesodinium_spp**: 红色中缢虫 (1016张)
    - **Tintinnids**: 有壳纤毛虫 (196张)
    - **Radiolaria**: 放射虫 (86张)
    """
)

# ========== 启动 ==========
if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🌐 启动Web界面...")
    print("   本地访问: http://127.0.0.1:7860")
    print("   按 Ctrl+C 关闭服务")
    print("=" * 60)
    demo.launch(share=False, server_name="127.0.0.1", server_port=7860)