@echo off
chcp 65001 >nul
title 海洋浮游动物识别系统
color 0A

echo ========================================
echo   海洋浮游动物图像智能识别系统
echo   正在启动...
echo ========================================
echo.

if not exist "best.pt" (
    echo [警告] 未找到模型文件 best.pt
    pause
    exit /b
)

echo [信息] 模型加载完成
echo [信息] 正在启动Web服务...
echo.

python app.py

pause