# 🚀 Quick Start Guide

## 快速启动指南

### 一、环境检查

确保你已安装：
- ✅ Python 3.8 或更高版本
- ✅ Node.js 16 或更高版本  
- ✅ npm 或 yarn

检查命令：
```bash
python --version
node --version
npm --version
```

### 二、启动步骤

#### 步骤 1: 启动后端服务器

打开第一个终端窗口：

```bash
# 进入后端目录
cd /Users/mzlai/Documents/course/database/pre/campus-marketplace-demo/backend

# 安装依赖
pip install -r requirements.txt

# 初始化数据库（创建13张表）
python database.py

# 生成演示数据（用户、商品、订单等）
python seed_data.py

# 启动Flask服务器
python app.py
```

✅ 看到 `Running on http://localhost:5000` 表示后端启动成功！

#### 步骤 2: 启动前端应用

打开第二个终端窗口：

```bash
# 进入前端目录
cd /Users/mzlai/Documents/course/database/pre/campus-marketplace-demo/frontend

# 安装依赖（首次运行需要，可能需要几分钟）
npm install

# 启动开发服务器
npm run dev
```

✅ 看到 `Local: http://localhost:3000` 表示前端启动成功！

#### 步骤 3: 访问应用

在浏览器中打开：
```
http://localhost:3000
```

### 三、演示账号

使用以下任一账号登录：

| 用户名 | 密码 | 专业 |
|--------|------|------|
| alice_wang | pass123 | 计算机科学 |
| bob_chen | pass123 | 商业管理 |
| carol_li | pass123 | 心理学 |

### 四、功能演示流程

#### 🛍️ 作为买家：

1. **浏览商品**
   - 首页查看所有在售商品
   - 使用搜索和筛选功能

2. **查看详情**
   - 点击任意商品查看详细信息
   - 查看卖家信息和历史评价

3. **出价/购买**
   - 固定价格商品：点击"立即购买"
   - 可议价商品：输入出价金额和留言
   - 竞拍商品：参与竞价

4. **查看订单**
   - 导航栏 → Orders
   - 查看购买历史

#### 📦 作为卖家：

1. **发布商品**
   - 点击 "Sell Item" 按钮
   - 填写商品信息（在 Orders 页面可以看到已有的listing）

2. **管理出价**
   - 查看买家的出价
   - 接受或拒绝出价

3. **查看销售**
   - Orders → Sales 标签
   - 查看销售历史

#### ❤️ 其他功能：

- **收藏商品**：点击商品上的❤️图标
- **私信沟通**：在商品详情页联系卖家
- **查看消息**：导航栏 → Messages
- **评价交易**：完成交易后撰写评价

### 五、数据库展示

项目包含 **13 张核心数据表**：

#### 1️⃣ 注册模块
- `campus_locations` - 8个校区位置
- `users` - 10个演示用户
- `addresses` - 用户地址

#### 2️⃣ 商品模块  
- `physical_items` - 15个商品
- `sale_listings` - 销售列表
- `item_images` - 商品图片

#### 3️⃣ 交易模块
- `bids` - 出价记录
- `orders` - 订单（3笔已完成）
- `payments` - 支付记录

#### 4️⃣ 评价模块
- `reviews` - 6条评价
- `reports` - 举报记录

#### 5️⃣ 辅助功能
- `favorites` - 12个收藏
- `private_messages` - 10条私信

### 六、查看数据库

如果你想直接查看数据库内容：

```bash
cd campus-marketplace-demo/backend

# 使用 SQLite 命令行
sqlite3 campus_marketplace.db

# 查看所有表
.tables

# 查看用户表
SELECT * FROM users;

# 查看商品列表
SELECT * FROM sale_listings;

# 退出
.quit
```

或者使用可视化工具：
- [DB Browser for SQLite](https://sqlitebrowser.org/)
- VS Code 插件: SQLite Viewer

### 七、常见问题

#### Q: 端口被占用？
```bash
# 修改后端端口（app.py 最后一行）
app.run(debug=True, port=5001)

# 修改前端端口（vite.config.js）
server: { port: 3001 }
```

#### Q: 依赖安装失败？
```bash
# Python 依赖
pip install Flask flask-cors

# Node 依赖
npm install --legacy-peer-deps
```

#### Q: 数据库错误？
```bash
# 删除旧数据库，重新初始化
rm campus_marketplace.db
python database.py
python seed_data.py
```

#### Q: 前端无法连接后端？
检查：
1. 后端是否在 `http://localhost:5000` 运行
2. 浏览器控制台是否有 CORS 错误
3. `frontend/src/services/api.js` 中的 API_BASE_URL

### 八、演示要点

向他人展示时，可以重点演示：

1. **数据库设计**
   - 13张表的完整关系
   - 外键约束和级联操作
   - 索引优化

2. **核心功能**
   - 用户注册/登录流程
   - 商品发布和浏览
   - 竞价/议价机制 ⭐
   - 订单管理
   - 评价系统

3. **技术亮点**
   - RESTful API 设计
   - React 组件化开发
   - 响应式界面设计
   - 完整的用户体验流程

### 九、停止服务

#### 停止后端：
在后端终端按 `Ctrl + C`

#### 停止前端：
在前端终端按 `Ctrl + C`

### 十、重置数据

如需重置所有演示数据：

```bash
cd backend
rm campus_marketplace.db
python database.py
python seed_data.py
```

---

## 🎉 开始探索！

现在你可以开始使用这个校园二手交易市场demo了！

如有任何问题，请查看 `README.md` 获取更详细的信息。

