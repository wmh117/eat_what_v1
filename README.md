# 🍱 今天吃什么

一个帮助解决「选择困难症」的随机美食推荐 Web 应用。

## ✨ 功能特点

- **随机美食抽取**：点击按钮随机推荐一道美食
- **地点筛选**：支持西苑、东苑、北苑三个食堂的筛选
- **智能推荐**：未选择地点时随机推荐所有食堂美食
- **流畅动画**：抽取过程有炫酷的滚动动画效果
- **安全管理**：添加/删除接口仅限本地访问

## 🛠 技术栈

| 分类 | 技术 |
|------|------|
| 前端框架 | Vue 3 + Vite |
| 后端框架 | FastAPI |
| 数据库 | MySQL + SQLAlchemy |
| HTTP客户端 | Axios |

## 🚀 快速开始

### 环境要求

- Python 3.10+
- Node.js 18+
- MySQL 8.0+

### 安装步骤

```bash
# 1. 克隆项目
git clone https://github.com/yourusername/eat_what.git
cd eat_what

# 2. 安装后端依赖
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt

# 3. 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入你的数据库配置

# 4. 初始化数据库
python init_db.py    # 创建数据库表（不会删除现有数据）
python seed.py       # 填充初始数据

# 5. 安装前端依赖并构建
cd frontend
npm install
npm run build

# 6. 启动服务
cd ..
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

访问 http://localhost:8000 即可使用！

### 数据库初始化说明

| 脚本 | 功能 | 风险 |
|------|------|------|
| `init_db.py` | 创建数据库表结构 | ✅ 安全：不会删除现有数据 |
| `seed.py` | 填充初始美食数据 | ✅ 安全：会检查重复，不会覆盖 |

> ⚠️ 注意：`seed.py` 需要你自己创建。复制 `seed_example.py` 为 `seed.py`，然后修改为你自己的数据。

## 📁 项目结构

```
eat_what/
├── main.py              # FastAPI 应用入口
├── models.py            # 数据库模型
├── schemas.py           # Pydantic 模型
├── init_db.py           # 数据库初始化
├── seed.py              # 初始数据填充
├── requirements.txt     # Python 依赖
├── database.py          # 数据库连接配置
├── routers/
│   └── foods.py         # 美食相关 API 路由
└── frontend/            # Vue 前端项目
    ├── src/
    │   ├── App.vue      # 主组件
    │   ├── main.js      # 入口文件
    │   └── style.css    # 全局样式
    └── package.json
```

## 🔌 API 接口

| 方法 | 路径 | 功能 |
|------|------|------|
| GET | /foods/ | 获取美食列表 |
| GET | /foods/random-food | 随机获取一道美食 |
| POST | /foods/ | 添加美食（仅限本地） |
| DELETE | /foods/{id} | 删除美食（仅限本地） |

## 📝 License

MIT License