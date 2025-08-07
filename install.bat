chcp 65001 >nul
@echo off
echo ========================================
echo 对标账号数据分析系统 - 安装脚本
echo ========================================

echo.
echo 正在检查环境...

REM 检查Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未找到Python，请先安装Python 3.8
    echo 下载地址：https://www.python.org/downloads/
    pause
    exit /b 1
)
echo ✓ Python已安装

REM 检查Node.js
node --version >nul 2>&1
if %errorlevel% neq 0 (
    echo 错误：未找到Node.js，请先安装Node.js 20
    echo 下载地址：https://nodejs.org/
    pause
    exit /b 1
)
echo ✓ Node.js已安装

echo.
echo 正在安装Python依赖...
cd backend
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo 错误：Python依赖安装失败
    pause
    exit /b 1
)
echo ✓ Python依赖安装完成
cd ..
echo.
echo 正在安装Node.js依赖...
cd frontend
pnpm install
if %errorlevel% neq 0 (
    echo 错误：Node.js依赖安装失败
    pause
    exit /b 1
)
echo ✓ Node.js依赖安装完成

echo.
echo ========================================
echo 安装完成！
echo ========================================
echo.
echo 请确保：
echo 1. MySQL服务正在运行
echo 2. 已创建数据库：benchmark_analysis
echo 3. 已安装Firefox 130+
echo 4. geckodriver在正确位置
echo.
echo 运行 start.bat 启动服务
echo.
pause