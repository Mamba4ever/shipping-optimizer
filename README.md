# 🚚 跨境物流智能比价系统

> 多承运商运费实时比价，支持云途物流、万邦速达、极速国际、守务国际、优时达等，含EU关税、化妆品/含电/仿牌货型识别。

---

## ✨ 功能亮点

- 📦 **947+ 条线路**，5 大承运商，覆盖欧美澳等主要目的地
- ⚖️ **重量阶梯自动匹配**，自动套用最优费率
- 🧴 普货 / 化妆品 / 含电 / 仿牌 多货型报价
- 🇪🇺 EU 5€ 关税规则自动计算（非DDP线路）
- 📊 图表可视化对比，一眼看出最优线路
- ☁️ **云端中央库同步**：管理员更新报价后推送GitHub，同事 `git pull` 即可同步最新价格

---

## 🖥️ 系统要求

| 要求 | 说明 |
|------|------|
| 操作系统 | macOS 10.15+ |
| Python | **Python 3.8+**（系统自带或从官网安装） |
| 浏览器 | Chrome / Safari / Edge（任意现代浏览器） |
| 网络 | **不需要**，完全离线运行 |

---

## 🚀 快速开始（3步）

### 第一步：获取代码

```bash
git clone https://github.com/Mamba4ever/shipping-optimizer.git
cd shipping-optimizer
```

> 如果没有安装 Git，可以点击 GitHub 页面右上角 **「Code → Download ZIP」** 下载后解压。

---

### 第二步：启动系统

**方法A（推荐）：双击启动**

在 Finder 中找到 `start.command` 文件，**右键 → 打开**（首次需要右键打开以信任），之后双击即可。

> ⚠️ **首次运行提示**：macOS 会弹出安全提示，点击「打开」即可，仅需一次。

**方法B：终端启动**

```bash
python3 server.py
```

---

### 第三步：访问系统

浏览器会**自动打开** `http://localhost:8088`

如未自动打开，手动在浏览器中访问：
```
http://localhost:8088
```

---

## 🔄 同步最新报价

管理员更新报价后会推送到 GitHub，你只需在终端运行：

```bash
# 进入项目目录
cd shipping-optimizer

# 拉取最新报价数据
git pull

# 重启服务（如已在运行，关闭后重新启动即可）
```

或者双击 `start.command` 重启，系统会自动加载最新数据。

---

## 📁 文件说明

```
shipping-optimizer/
├── index.html          # 前端比价界面（无需修改）
├── server.py           # 本地服务器（无需修改）
├── initial_data.json   # 📋 线路价格数据库（由管理员维护）
└── start.command       # 🖱️ 双击启动脚本（macOS）
```

---

## ❓ 常见问题

**Q：双击 start.command 没有反应？**

打开「终端」，运行以下命令赋予权限：
```bash
chmod +x /path/to/shipping-optimizer/start.command
```

**Q：浏览器显示"无法访问此网站"？**

说明服务未启动，请重新双击 `start.command` 或在终端运行 `python3 server.py`。

**Q：端口 8088 被占用？**

终端运行以下命令释放端口后重试：
```bash
lsof -ti:8088 | xargs kill -9
```

**Q：pull 后数据没更新？**

关闭浏览器标签页，重新访问 `http://localhost:8088`（或按 `Cmd+Shift+R` 强制刷新）。

---

## 📞 联系管理员

报价数据由管理员统一维护，如发现价格异常或需要添加线路，请联系管理员更新并推送到 GitHub。
