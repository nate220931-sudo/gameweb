# 如何把迷你游戏厅部署到 GitHub（GitHub Pages）

部署后你会得到一个类似 `https://你的用户名.github.io/仓库名/` 的网址，任何人点开即可游玩。

---

## 一、前置准备

1. **注册 GitHub 账号**  
   若没有：打开 [github.com](https://github.com) 注册并登录。

2. **本机安装 Git**  
   - 下载：[https://git-scm.com/download/win](https://git-scm.com/download/win)（Windows）  
   - 安装时按默认选项即可。安装后在命令行输入 `git --version` 能出现版本号即表示成功。

---

## 二、在 GitHub 上新建仓库

1. 登录 GitHub，点击右上角 **「+」→「New repository」**。

2. 填写：
   - **Repository name**：例如 `game-website` 或 `mini-games`（只能英文、数字、短横线）。
   - **Description**：可选，如「迷你游戏厅」。
   - **Public**：选 Public。
   - **不要**勾选 "Add a README file"（我们本地已有文件）。
   - 点击 **「Create repository」**。

3. 创建完成后，记下仓库地址，形如：  
   `https://github.com/你的用户名/仓库名.git`  
   例如：`https://github.com/zhangsan/game-website.git`。

---

## 三、在本地用 Git 上传项目

在**项目文件夹**（即包含 `index.html`、`style.css` 等文件的 `game-website` 目录）里操作。

### 1. 打开终端 / 命令行

- 在该文件夹里**右键 →「在终端中打开」**，或  
- 打开「命令提示符」/「PowerShell」，执行 `cd` 进入该文件夹，例如：  
  `cd C:\Users\M\game-website`

### 2. 初始化仓库并提交

依次执行（把下面 `你的用户名` 和 `仓库名` 换成你自己的）：

```bash
# 初始化 Git 仓库
git init

# 添加当前目录所有文件
git add .

# 第一次提交
git commit -m "迷你游戏厅首次提交"

# 添加远程仓库（替换成你的仓库地址）
git remote add origin https://github.com/你的用户名/仓库名.git

# 推送到 GitHub（主分支名多为 main）
git branch -M main
git push -u origin main
```

若提示输入账号密码：GitHub 已不再支持账号密码推送，需要改用 **Personal Access Token** 或 **SSH**。

**用 Token 的方式（推荐）：**

1. GitHub 网页：右上角头像 → **Settings** → 左侧最下方 **Developer settings** → **Personal access tokens** → **Tokens (classic)**。  
2. **Generate new token (classic)**，勾选 **repo**，生成后**复制保存**（只显示一次）。  
3. 推送时：
   - 用户名：你的 GitHub 用户名  
   - 密码：粘贴刚才的 **Token**（不要用登录密码）。

---

## 四、开启 GitHub Pages

1. 打开你的仓库页面，点击 **「Settings」**。

2. 左侧找到 **「Pages」**。

3. **Build and deployment** 下：
   - **Source** 选 **「Deploy from a branch」**。
   - **Branch** 选 **main**（或你推送的分支），右边选 **/ (root)**。
   - 点 **Save**。

4. 等一两分钟，页面上方会出现提示：  
   **Your site is live at `https://你的用户名.github.io/仓库名/`**。

这个链接就是你的游戏厅地址，用手机、电脑浏览器打开即可玩。

---

## 五、以后更新网站怎么操作

修改了本地文件（例如改了某个游戏）后，在同一项目目录执行：

```bash
git add .
git commit -m "更新了某某游戏"
git push
```

推送成功后，GitHub Pages 会自动重新部署，过一两分钟刷新页面即可看到更新。

---

## 六、常见问题

**Q：打开 Pages 网址显示 404？**  
- 确认仓库里**根目录**有 `index.html`（不要只在子文件夹里）。  
- 确认 Pages 的 Branch 选的是 **main**，目录选 **/ (root)**。  
- 多等几分钟再试。

**Q：推送时提示没有权限 / 认证失败？**  
- 用 **Personal Access Token** 代替登录密码（见上文「用 Token 的方式」）。  
- 或配置 SSH 密钥后再用 `git@github.com:用户名/仓库名.git` 作为 remote。

**Q：网址是 `https://用户名.github.io/仓库名/`，最后要带斜杠吗？**  
- 带不带斜杠一般都会跳转到正确页面；建议分享时用带斜杠的完整地址，例如：  
  `https://你的用户名.github.io/game-website/`。

---

部署完成后，把 **Your site is live at …** 里的链接发给别人，即可在任意客户端「点击网址就可玩」。
