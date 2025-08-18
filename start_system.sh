#!/bin/bash

echo "========================================"
echo "启动对标账号数据AI采集分析系统"
echo "========================================"

echo ""
echo "检查后端web目录是否存在前端文件..."
if [ ! -f "backend/web/index.html" ]; then
    echo "警告：前端文件不存在！"
    echo "请先运行 ./build.sh 构建前端项目"
    echo ""
    exit 1
fi

echo ""
echo "检查Python环境..."
if ! command -v python3 &> /dev/null; then
    echo "错误：未找到Python环境！"
    echo "请确保已安装Python3并添加到PATH环境变量"
    exit 1
fi

echo ""
echo "检查后端依赖..."
if [ ! -d "backend/__pycache__" ]; then
    echo "首次运行，正在初始化..."
    cd backend
    pip3 install -r requirements.txt
    cd ..
fi

echo ""
echo "启动后端服务器..."
echo "系统将在 http://localhost:5000 启动"
echo "按 Ctrl+C 停止服务器"
echo ""
cd backend
python3 app.py 