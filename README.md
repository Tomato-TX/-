[README.md](https://github.com/user-attachments/files/30251033/README.md)
# 自动点击确认按钮 - 使用说明

## 📁 文件放置位置

所有文件放在这个目录：
```
D:\code\python\
```

| 文件名 | 说明 |
|--------|------|
| `confirm_btn_template.png` | "确认"按钮模板图片 |
| `auto_click_simple.py` | 极简版脚本 |
| `auto_click_confirm.py` | 完整版脚本 |

---

## 🚀 安装步骤

### 1. 创建目录
打开文件资源管理器，在 D 盘创建文件夹：
```
D:\code\python
```

### 2. 安装 Python
如果没装过 Python：
- 访问 [python.org/downloads](https://www.python.org/downloads/)
- 下载最新版，安装时 **勾选 "Add Python to PATH"**

验证：打开命令提示符，输入 `python --version`，能看到版本号即可。

### 3. 安装依赖
打开命令提示符（Win+R → 输入 `cmd` → 回车），执行：
```bash
pip install pyautogui opencv-python
```

### 4. 放入文件
把下载的 3 个文件放到 `D:\code\python\` 目录下。

### 5. 检查模板
打开 `confirm_btn_template.png`，确认它和你弹窗里的"确认"按钮长得一样。

如果不一样，弹窗出现时按 `Win + Shift + S` 截图，**只框选金黄色确认按钮**，保存为 `confirm_btn_template.png` 覆盖原文件。

---

## ▶️ 运行脚本

### 方式一：极简版（推荐）

双击运行 `auto_click_simple.py`，黑窗口弹出即开始监控。

特点：
- ✅ 持续运行，不会自动退出
- ✅ 发现弹窗自动点击"确认"
- ✅ 点击后继续监控，等待下一次弹窗

### 方式二：完整版（命令行）

打开命令提示符，执行：
```bash
cd D:\code\python
python auto_click_confirm.py
```

可选参数：
```bash
# 每秒检测一次（更快响应弹窗）
python auto_click_confirm.py -i 1

# 提高匹配精度（如果误点了其他地方）
python auto_click_confirm.py -c 0.95

# 显示每次检测结果（调试用）
python auto_click_confirm.py -v
```

---

## ⏹️ 停止脚本

两种方法：

| 方法 | 操作 |
|------|------|
| **鼠标移左上角** | 将鼠标快速移到屏幕 **左上角**（最边缘），程序立即停止 |
| **Ctrl + C** | 在命令行/黑窗口里按 `Ctrl + C` |

---

## ⚠️ 注意事项

1. **分辨率一致**：模板图片必须和实际弹窗分辨率一致。换了显示器或改了分辨率，需要重新截图。

2. **弹窗可见**：弹窗不能被其他窗口遮挡，否则检测不到。

3. **后台运行**：脚本运行时可以做其他事，但不要遮挡弹窗。

---

## 🔧 常见问题

**Q: 提示 "模板图片不存在"**
> 确认 `confirm_btn_template.png` 放在 `D:\code\python\` 目录下。

**Q: 一直不点击**
> 1. 检查弹窗是否可见
> 2. 重新截图保存模板
> 3. 尝试降低置信度：修改脚本里的 `CONFIDENCE = 0.6`

**Q: 点了错误位置**
> 提高置信度：修改脚本里的 `CONFIDENCE = 0.95`，或重新精确截图。

**Q: 安装 opencv-python 报错**
> 换这个命令：
> ```bash
> pip install opencv-python-headless
> ```
