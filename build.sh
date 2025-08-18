#!/bin/bash

echo "========================================"
echo "开始构建前端项目并部署到后端"
echo "========================================"

echo ""
echo "1. 进入前端目录..."
cd frontend

echo ""
echo "2. 安装依赖（如果需要）..."
if [ ! -d "node_modules" ]; then
    echo "正在安装依赖..."
    npm install
else
    echo "依赖已存在，跳过安装"
fi

echo ""
echo "3. 构建前端项目..."
npm run build

echo ""
echo "4. 检查构建结果..."
if [ -d "dist" ]; then
    echo "构建成功！"
    echo "构建文件位于: frontend/dist"
else
    echo "构建失败！"
    exit 1
fi

echo ""
echo "5. 复制构建文件到后端web目录..."
if [ -d "dist" ]; then
    if [ -d "../backend/web" ]; then
        rm -rf "../backend/web"
    fi
    mkdir -p "../backend/web"
    cp -r dist/* "../backend/web/"
    echo "文件复制完成！"
    echo "已部署到: ../backend/web/"
fi

echo ""
echo "6. 清理临时文件..."
if [ -d "dist" ]; then
    rm -rf "dist"
fi

echo ""
echo "========================================"
echo "构建完成！"
echo "现在可以启动后端项目："
echo "cd backend"
echo "python app.py"
echo "========================================"
echo "" 