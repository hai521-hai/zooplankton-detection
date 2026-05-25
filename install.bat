@echo off
chcp 65001 >nul
title 海洋浮游动物识别系统 - 安装程序
color 0A

echo ========================================
echo   海洋浮游动物图像智能识别系统
echo   正在安装，请稍候...
echo ========================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未检测到Python
    pause
    exit /b
)

echo [1/3] Python环境检测正常

echo [2/3] 正在更新pip...
python -m pip install --upgrade pip -i https://pypi.tuna.tsinghua.edu.cn/simple >nul 2>&1

echo [3/3] 正在安装依赖包...
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

echo.
echo ========================================
echo   安装完成！运行 start.bat 启动系统
echo ========================================
pause