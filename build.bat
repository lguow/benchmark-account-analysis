@echo off
echo ========================================
echo 开始构建前端项目并部署到后端
echo ========================================

echo.
echo 1. 进入前端目录...
cd frontend

echo.
echo 2. 安装依赖（如果需要）...
if not exist "node_modules" (
    echo 正在安装依赖...
    npm install
) else (
    echo 依赖已存在，跳过安装
)

echo.
echo 3. 构建前端项目...
npm run build

echo.
echo 4. 检查构建结果...
if exist "dist" (
    echo 构建成功！
    echo 构建文件位于: frontend/dist
) else (
    echo 构建失败！
    pause
    exit /b 1
)

echo.
echo 5. 复制构建文件到后端web目录...
if exist "dist" (
    if exist "..\backend\web" (
        rmdir /s /q "..\backend\web"
    )
    mkdir "..\backend\web"
    xcopy "dist\*" "..\backend\web\" /e /y /q
    echo 文件复制完成！
    echo 已部署到: ..\backend\web\
)

echo.
echo 6. 清理临时文件...
if exist "dist" (
    rmdir /s /q "dist"
)

echo.
echo ========================================
echo 构建完成！
echo 现在可以启动后端项目：
echo cd backend
echo python app.py
echo ========================================
echo.
pause 