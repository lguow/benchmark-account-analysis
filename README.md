# 对标账号数据分析系统

## 项目简介

本系统是一个数据采集统计分析系统，主要功能是对"对标账号"及其作品，在某些平台的数据进行采集、清洗、分析、存储、统计、分类汇总、定期更新等。并时刻关注新冒出的同行，模仿和学习他们的内容形式、选题、文案结构、更新频率等等，然后采集内容，做[内容素材库]，自己模仿生成。

## 技术栈

### 后端
- Python 3.8
- Flask (Web框架)
- Selenium (自动化测试)
- BeautifulSoup (网页解析)
- PyMySQL (数据库操作)
- Schedule (定时任务)

### 前端
- Vue 3
- Element Plus (UI组件库)
- Pinia (状态管理)
- Vite (构建工具)

### 数据库
- MySQL

### 浏览器
- Firefox 130+
- geckodriver-v0.36.0-win64

## 系统架构

```
├── backend/          # 后端Python代码
│   ├── app.py       # Flask主应用
│   ├── database.py  # 数据库操作
│   ├── crawler.py   # 数据采集模块
│   ├── ai_analyzer.py # AI分析模块
│   └── config.py    # 配置文件
├── frontend/        # 前端Vue代码
│   ├── src/
│   │   ├── views/   # 页面组件
│   │   ├── stores/  # 状态管理
│   │   └── router/  # 路由配置
│   └── index.html   # HTML入口
├── geckodriver-v0.36.0-win64/ # Firefox驱动
├── requirements.txt # Python依赖
├── package.json     # Node.js依赖
└── README.md        # 项目说明
```

## 功能模块

### 1. 数据录入模块
- 支持抖音、快手、小红书平台
- 录入平台类型和主页链接
- 支持保存和保存并执行采集

### 2. 数据采集模块
- 自动采集账号基本信息（昵称、粉丝数、获赞数等）
- 采集内容详情（标题、文案、互动数据等）
- 支持手动触发采集

### 3. AI分析模块
- 通过豆包AI分析内容爆款原因
- 支持单个和批量分析
- 自动提取分析结果

### 4. 数据管理模块
- 账号列表查询和筛选
- 内容详情查看和编辑
- 支持删除操作

## 安装部署

### 环境要求

- Windows 10/11
- Python 3.8
- Node.js 20
- MySQL 5.7+
- Firefox 130+

### 快速安装

1. **运行安装脚本**
   ```bash
   install.bat
   ```

2. **初始化数据库**
   ```bash
   cd backend
   python init_db.py
   ```

3. **启动服务**
   ```bash
   start.bat
   ```

4. **访问系统**
   - 前端地址：http://localhost:3000
   - 后端API：http://localhost:5000

### 手动安装

#### 步骤一：安装运行环境

1. **安装Python 3.8**
   - 下载地址：https://www.python.org/downloads/
   - 确保pip可用

2. **安装Node.js 20**
   - 下载地址：https://nodejs.org/
   - 验证安装：`node --version` 和 `npm --version`

3. **安装MySQL 5.7+**
   - 下载地址：https://dev.mysql.com/downloads/mysql/
   - 创建数据库：`CREATE DATABASE benchmark_analysis CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;`

4. **安装Firefox 130+**
   - 下载地址：https://www.mozilla.org/firefox/
   - 确保版本在130以上

5. **配置geckodriver**
   - 确保geckodriver-v0.36.0-win64/geckodriver.exe在项目目录中
   - 或修改backend/config.py中的FIREFOX_DRIVER_PATH路径

#### 步骤二：项目安装

1. **安装Python依赖**
   ```bash
   pip install -r requirements.txt
   ```

2. **安装Node.js依赖**
   ```bash
   npm install
   ```

#### 步骤三：数据库初始化

1. **运行数据库初始化脚本**
   ```bash
   cd backend
   python init_db.py
   ```

#### 步骤四：启动服务

1. **启动后端服务**
   ```bash
   cd backend
   python app.py
   ```

2. **启动前端服务（新终端）**
   ```bash
   npm run dev
   ```

## 使用说明

### 1. 添加对标账号
1. 点击"新增账号"按钮
2. 选择平台类型（抖音/快手/小红书）
3. 输入主页链接
4. 点击"保存并执行采集"自动采集数据

### 2. 查看账号列表
- 支持按平台类型、昵称、粉丝数等条件筛选
- 可以编辑、删除账号信息
- 点击"查看详情"进入详情页面

### 3. 账号详情页面
- 显示账号基本信息
- 点击"执行采集"重新采集数据
- 查看该账号下的所有内容

### 4. 内容管理
- 查看内容列表和详细信息
- 支持编辑内容信息
- 点击"执行AI分析"分析爆款原因
- 支持批量AI分析

## 系统测试

运行系统测试脚本验证所有功能：

```bash
python test_system.py
```

测试内容包括：
- 数据库连接
- 浏览器驱动
- 后端API
- 前端服务

## 注意事项

1. **浏览器驱动**
   - 确保geckodriver在系统PATH中
   - 或者修改config.py中的FIREFOX_DRIVER_PATH路径

2. **数据库连接**
   - 确保MySQL服务正在运行
   - 检查数据库连接配置是否正确

3. **网络环境**
   - 确保能够访问目标平台网站
   - 某些平台可能需要登录或验证码

4. **AI分析**
   - 需要能够访问豆包AI网站
   - 分析过程可能需要较长时间

## 故障排除

### 常见问题

1. **Firefox驱动问题**
   ```
   错误：Firefox驱动初始化失败
   解决：检查geckodriver路径和Firefox版本
   ```

2. **数据库连接失败**
   ```
   错误：数据库连接失败
   解决：检查MySQL服务和连接配置
   ```

3. **采集失败**
   ```
   错误：采集账号数据失败
   解决：检查网络连接和目标网站可访问性
   ```

4. **AI分析失败**
   ```
   错误：AI分析失败
   解决：检查豆包AI网站可访问性和页面结构变化
   ```

## 开发说明

### 后端开发
- 使用Flask框架
- 数据库操作使用PyMySQL
- 爬虫使用Selenium + BeautifulSoup
- AI分析通过自动化访问豆包AI

### 前端开发
- 使用Vue 3 + Composition API
- UI组件使用Element Plus
- 状态管理使用Pinia
- 构建工具使用Vite

### 数据库设计
- benchmark_accounts：对标账号表
- content_details：内容详情表
- 支持外键关联和级联删除

## 更新日志

### v1.0.0 (2025-08-05)
- 初始版本发布
- 支持抖音、快手、小红书平台
- 实现基础的数据采集和AI分析功能
- 完成前端界面开发

## 许可证

本项目仅供学习和研究使用，请遵守相关法律法规和平台使用条款。 