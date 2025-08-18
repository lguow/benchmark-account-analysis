# 快速开始指南

## 🚀 一键部署

### Windows用户
```cmd
# 1. 构建前端并部署
build.bat

# 2. 启动系统
start_system.bat
```

### Linux/macOS用户
```bash
# 1. 构建前端并部署
./build.sh

# 2. 启动系统
./start_system.sh
```

## 🌐 访问系统

启动成功后，在浏览器中访问：
```
http://localhost:5000
```

## 📁 项目结构

```
benchmark-account-analysis/
├── frontend/          # Vue3前端项目
├── backend/           # Flask后端项目
│   └── web/          # 前端构建文件（部署后生成）
├── build.bat         # Windows构建脚本
├── build.sh          # Linux/macOS构建脚本
├── start_system.bat  # Windows启动脚本
├── start_system.sh   # Linux/macOS启动脚本
└── test_deployment.py # 部署测试脚本
```

## 🔧 开发模式

### 前端开发
```bash
cd frontend
npm run dev
```
访问: http://localhost:3000

### 后端开发
```bash
cd backend
python app.py
```
API地址: http://localhost:5000

## ✅ 验证部署

运行测试脚本验证部署是否成功：
```bash
python test_deployment.py
```

## 📝 主要特性

- ✅ 前端打包后集成到后端
- ✅ 只需启动后端即可运行完整系统
- ✅ 支持hash路由，页面刷新无问题
- ✅ 跨平台支持（Windows/Linux/macOS）
- ✅ 自动化构建和部署脚本
- ✅ 完整的测试验证

## 🆘 常见问题

1. **构建失败**：检查Node.js版本（需要20.19.0+）
2. **启动失败**：检查Python版本（需要3.8+）
3. **端口占用**：修改backend/app.py中的端口配置
4. **依赖问题**：删除node_modules后重新安装

详细说明请参考 [DEPLOYMENT.md](./DEPLOYMENT.md) 