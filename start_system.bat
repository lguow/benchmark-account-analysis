@echo off
echo ========================================
echo 启动对标账号数据AI采集分析系统
echo ========================================

echo.
echo 检查后端web目录是否存在前端文件...
if not exist "backend\web\index.html" (
    echo 警告：前端文件不存在！
    echo 请先运行 build.bat 构建前端项目
    echo.
    pause
    exit /b 1
)

echo.
echo 检查Python环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到Python环境！
    echo 请确保已安装Python并添加到PATH环境变量
    pause
    exit /b 1
)

echo.
echo 检查后端依赖...
if not exist "backend\__pycache__" (
    echo 首次运行，正在初始化...
    cd backend
    pip install -r requirements.txt
    cd ..
)

echo.
echo 启动后端服务器...
echo 系统将在 http://localhost:5000 启动
echo 按 Ctrl+C 停止服务器
echo.
cd backend
python app.py 