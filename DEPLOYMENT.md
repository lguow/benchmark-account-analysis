# 对标账号数据AI采集分析系统 - 部署说明

## 系统架构

本系统采用前后端分离架构：
- **前端**: Vue 3 + Element Plus + Vite
- **后端**: Flask + SQLite + Selenium
- **部署方式**: 前端打包后集成到后端，统一部署

## 快速开始

### 1. 环境要求

- **Node.js**: 20.19.0 或更高版本
- **Python**: 3.8 或更高版本
- **npm**: 包管理器（Node.js自带）

### 2. 构建和部署

#### Windows系统

1. **构建前端并部署**：
   ```cmd
   build.bat
   ```

2. **启动系统**：
   ```cmd
   start_system.bat
   ```

3. **测试部署**（可选）：
   ```cmd
   python test_deployment.py
   ```

#### Linux/macOS系统

1. **构建前端并部署**：
   ```bash
   ./build.sh
   ```

2. **启动系统**：
   ```bash
   ./start_system.sh
   ```

3. **测试部署**（可选）：
   ```bash
   python3 test_deployment.py
   ```

#### 方法二：手动操作

1. **安装前端依赖**：
   ```bash
   cd frontend
   npm install
   ```

2. **构建前端**：
   ```bash
   npm run build
   ```

3. **复制构建文件到后端**：
   ```bash
   # 确保 backend/web 目录存在
   xcopy frontend\dist\* backend\web\ /e /y
   ```

4. **安装后端依赖**：
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

5. **启动后端服务**：
   ```bash
   python app.py
   ```

### 3. 访问系统

启动成功后，在浏览器中访问：
```
http://localhost:5000
```

## 目录结构

```
benchmark-account-analysis/
├── frontend/                 # 前端项目
│   ├── src/                 # 源代码
│   ├── dist/                # 构建输出（临时）
│   └── package.json         # 前端依赖配置
├── backend/                 # 后端项目
│   ├── web/                 # 前端构建文件部署目录
│   ├── app.py              # Flask主应用
│   └── requirements.txt     # Python依赖
├── build.bat               # 构建脚本
├── start_system.bat        # 启动脚本
└── DEPLOYMENT.md           # 部署说明
```

## 开发模式

### 前端开发

```bash
cd frontend
npm run dev
```

前端开发服务器将在 `http://localhost:3000` 启动，并自动代理API请求到后端。

### 后端开发

```bash
cd backend
python app.py
```

后端API服务器将在 `http://localhost:5000` 启动。

## 注意事项

1. **首次运行**：系统会自动安装依赖并初始化数据库
2. **前端更新**：修改前端代码后需要重新运行 `build.bat`（Windows）或 `./build.sh`（Linux/macOS）
3. **端口冲突**：如果5000端口被占用，请修改 `backend/app.py` 中的端口配置
4. **数据库**：系统使用SQLite数据库，数据文件位于 `backend/benchmark_analysis.db`
5. **路由模式**：前端使用hash路由模式，支持页面刷新和直接访问

## 故障排除

### 常见问题

1. **前端构建失败**
   - 检查Node.js版本是否符合要求
   - 确保npm已正确安装
   - 删除 `frontend/node_modules` 后重新安装依赖

2. **后端启动失败**
   - 检查Python版本是否符合要求
   - 确保所有Python依赖已正确安装
   - 检查端口是否被占用

3. **页面无法访问**
   - 确保前端文件已正确部署到 `backend/web` 目录
   - 检查后端服务是否正常启动
   - 查看浏览器控制台是否有错误信息

### 日志查看

- 后端日志：在启动后端的终端窗口中查看
- 前端日志：在浏览器开发者工具的控制台中查看

## 更新部署

当需要更新系统时：

1. 拉取最新代码
2. 运行 `build.bat`（Windows）或 `./build.sh`（Linux/macOS）重新构建前端
3. 重启后端服务

系统会自动处理数据库迁移和依赖更新。 