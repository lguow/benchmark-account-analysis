# 对标账号数据分析系统 - 项目结构

## 目录结构

```
admin/
├── 《对标账号数据分析系统》设计说明书.md    # 项目设计文档
├── README.md                              # 项目说明文档
├── PROJECT_STRUCTURE.md                   # 项目结构说明
├── requirements.txt                       # Python依赖文件
├── install.bat                           # 安装脚本
├── start.bat                             # 快速启动脚本
├── deploy.bat                            # 完整部署脚本
├── geckodriver-v0.36.0-win64/           # Firefox驱动目录
│   └── geckodriver.exe                   # Firefox驱动文件
├── backend/                              # 后端Python代码
│   ├── app.py                           # Flask主应用
│   ├── database.py                      # 数据库操作类
│   ├── crawler.py                       # 数据采集模块
│   ├── ai_analyzer.py                   # AI分析模块
│   ├── config.py                        # 配置文件
│   └── init_db.py                       # 数据库初始化脚本
└── frontend/                            # 前端Vue代码
    ├── index.html                       # HTML入口文件
    ├── src/
    │   ├── main.js                      # Vue应用入口
    │   ├── App.vue                      # 根组件
    │   ├── router/
    │   │   └── index.js                 # 路由配置
    │   ├── stores/
    │   │   └── account.js               # 账号状态管理
    │   └── views/
    │       ├── AccountList.vue          # 账号列表页面
    │       └── AccountDetail.vue        # 账号详情页面
    ├── vite.config.js                   # Vite配置文件
    └── package.json                     # 前端依赖配置
```

## 文件说明

### 核心文档
- **《对标账号数据分析系统》设计说明书.md**: 项目设计文档，包含需求分析、架构设计、数据库设计等
- **README.md**: 项目说明文档，包含安装部署、使用说明等
- **PROJECT_STRUCTURE.md**: 项目结构说明文档

### 配置文件
- **requirements.txt**: Python后端依赖包列表
- **package.json**: Node.js前端依赖包配置
- **vite.config.js**: Vite构建工具配置文件

### 部署脚本
- **install.bat**: 安装脚本，检查环境并安装依赖
- **start.bat**: 快速启动脚本，启动前后端服务
- **deploy.bat**: 完整部署脚本，包含环境检查和启动

### 后端代码 (backend/)
- **app.py**: Flask主应用，包含所有API接口
- **database.py**: 数据库操作类，包含表的创建和CRUD操作
- **crawler.py**: 数据采集模块，使用Selenium进行网页爬取
- **ai_analyzer.py**: AI分析模块，通过豆包AI分析内容
- **config.py**: 配置文件，包含数据库和浏览器配置
- **init_db.py**: 数据库初始化脚本，创建表和测试数据

### 前端代码 (frontend/)
- **index.html**: HTML入口文件
- **src/main.js**: Vue应用入口，配置插件和路由
- **src/App.vue**: 根组件，包含页面布局
- **src/router/index.js**: 路由配置，定义页面路由
- **src/stores/account.js**: Pinia状态管理，包含API调用
- **src/views/AccountList.vue**: 账号列表页面，包含查询和表格
- **src/views/AccountDetail.vue**: 账号详情页面，包含详情和内容列表

### 驱动文件
- **geckodriver-v0.36.0-win64/**: Firefox浏览器驱动目录
- **geckodriver.exe**: Firefox驱动文件，用于Selenium自动化

## 技术架构

### 后端架构
```
Flask应用
├── 路由层 (app.py)
├── 业务逻辑层
│   ├── 数据库操作 (database.py)
│   ├── 数据采集 (crawler.py)
│   └── AI分析 (ai_analyzer.py)
└── 配置层 (config.py)
```

### 前端架构
```
Vue应用
├── 路由层 (router/)
├── 状态管理 (stores/)
├── 页面组件 (views/)
└── 根组件 (App.vue)
```

### 数据库设计
```
benchmark_accounts (对标账号表)
├── id: 主键
├── platform: 平台类型
├── homepage_url: 主页链接
├── nickname: 昵称
├── followers_count: 粉丝数
├── likes_count: 获赞数
├── works_count: 作品数
├── update_frequency: 更新频率
└── collect_date: 采集日期

content_details (内容详情表)
├── id: 主键
├── account_id: 账号ID (外键)
├── content_url: 内容页链接
├── title: 标题
├── content_text: 文案
├── likes_count: 点赞数
├── comments_count: 评论数
├── collects_count: 收藏数
├── shares_count: 转发数
├── publish_time: 发布时间
└── viral_reason_analysis: 爆款原因分析
```

## 功能模块

### 1. 数据录入模块
- 支持抖音、快手、小红书平台
- 录入平台类型和主页链接
- 支持保存和保存并执行采集

### 2. 数据采集模块
- 自动采集账号基本信息
- 采集内容详情数据
- 支持手动触发采集

### 3. AI分析模块
- 通过豆包AI分析内容爆款原因
- 支持单个和批量分析
- 自动提取分析结果

### 4. 数据管理模块
- 账号列表查询和筛选
- 内容详情查看和编辑
- 支持删除操作

## 部署流程

1. **环境准备**
   - 安装Python 3.8
   - 安装Node.js 20
   - 安装MySQL 5.7+
   - 安装Firefox 130+

2. **项目安装**
   ```bash
   install.bat
   ```

3. **数据库初始化**
   ```bash
   cd backend
   python init_db.py
   ```

4. **启动服务**
   ```bash
   start.bat
   ```

5. **访问系统**
   - 前端：http://localhost:3000
   - 后端：http://localhost:5000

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
- 使用MySQL数据库
- 支持外键关联和级联删除
- 使用utf8mb4字符集

## 注意事项

1. **浏览器驱动**
   - 确保geckodriver在正确位置
   - 检查Firefox版本兼容性

2. **数据库连接**
   - 确保MySQL服务正在运行
   - 检查数据库连接配置

3. **网络环境**
   - 确保能够访问目标平台网站
   - 确保能够访问豆包AI网站

4. **权限要求**
   - 确保有足够的数据库操作权限
   - 确保有文件读写权限 