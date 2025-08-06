chcp 65001 >nul
@echo off
echo ========================================
echo 对标账号数据分析系统 - 快速启动
echo ========================================

echo.
echo 正在启动后端服务...
start "后端服务" cmd /k "cd backend && python app.py"

echo 等待后端服务启动...
timeout /t 3 /nobreak >nul

echo 正在启动前端服务...
start "前端服务" cmd /k "cd frontend && pnpm run dev"

echo.
echo ========================================
echo 服务启动完成！
echo ========================================
echo.
echo 后端服务：http://localhost:5000
echo 前端服务：http://localhost:3000
echo.
echo 请打开浏览器访问：http://localhost:3000
echo.
echo 按任意键退出...
pause >nul