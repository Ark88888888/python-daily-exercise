# Git 速查表

> 适用场景：本地写代码 + 推送到 GitHub，PyCharm / 命令行都能用。
> 记不住命令没关系，先把「工作区 → 暂存区 → 本地仓库 → 远程仓库」这条主线记住。

---

## 一、四个区域，一条主线

```
工作区              暂存区              本地仓库            远程仓库
(你改的文件)  --add-->  (git add)  --commit-->  (.git)  --push-->  (GitHub)
                                                       <--pull--
```

| 区域 | 存在哪 | 作用 |
|---|---|---|
| 工作区 | 你看到的文件夹 | 实际改代码的地方 |
| 暂存区 | `.git/index` | 挑出「这次要提交哪些改动」 |
| 本地仓库 | `.git/objects` | 存历史版本，离线也能提交 |
| 远程仓库 | GitHub 服务器 | 备份 + 多人协作 |

---

## 二、一次性配置（每台电脑只做一次）

```bash
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"
git config --global init.defaultBranch main
```

查看配置是否生效：

```bash
git config --list
```

---

## 三、开始一个仓库

| 场景 | 命令 |
|---|---|
| 新建本地仓库 | `git init` |
| 克隆别人的仓库 | `git clone git@github.com:用户名/仓库名.git` |
| 已有本地项目关联远程 | `git remote add origin git@github.com:用户名/仓库名.git` |

改远程地址（比如从 HTTPS 换成 SSH）：

```bash
git remote set-url origin git@github.com:用户名/仓库名.git
git remote -v          # 查看当前远程地址
```

---

## 四、日常三板斧（90% 的时间只用这三条）

```bash
git status              # 看现在有什么改动
git add .               # 把所有改动放进暂存区
git commit -m "说明"    # 提交到本地仓库
```

推送和拉取：

```bash
git push                # 本地 → 远程
git pull                # 远程 → 本地（等于 fetch + merge）
```

### add 的几种写法

```bash
git add 文件名.py        # 只加单个文件
git add .               # 加当前目录所有改动
git add -A              # 加全部改动（含删除）
git add -p              # 逐个片段确认，精细控制
```

### commit 说明怎么写

```
第一行：一句话说清做了什么（50 字内）
空一行
第二行开始：为什么改、影响什么
```

好的例子：`修复两数相加进位丢失的问题`
差的例子：`update`、`修改`、`1`

---

## 五、查看历史

| 命令 | 作用 |
|---|---|
| `git log` | 完整历史 |
| `git log --oneline` | 一行一条，最常用 |
| `git log --oneline --graph --all` | 带分支图 |
| `git show 提交号` | 看某次提交改了什么 |
| `git diff` | 工作区 vs 暂存区 |
| `git diff --staged` | 暂存区 vs 最后一次提交 |
| `git blame 文件名` | 每行是谁改的 |

---

## 六、分支

| 命令 | 作用 |
|---|---|
| `git branch` | 查看本地分支 |
| `git branch -a` | 查看所有分支（含远程） |
| `git branch 新分支名` | 创建分支 |
| `git switch 分支名` | 切换分支 |
| `git switch -c 新分支名` | 创建并切换（推荐） |
| `git merge 分支名` | 把该分支合并到当前分支 |
| `git branch -d 分支名` | 删除已合并分支 |
| `git branch -D 分支名` | 强制删除 |

推送新分支并建立跟踪：

```bash
git push -u origin 分支名
```

---

## 七、撤销与回退（最容易出错，重点看）

### 7.1 只改了文件，还没 add

```bash
git restore 文件名        # 丢弃工作区改动，回到上次提交的样子
git restore .            # 丢弃所有工作区改动（危险，改了就没了）
```

### 7.2 已经 add，还没 commit

```bash
git restore --staged 文件名    # 从暂存区撤出，改动还在工作区
```

### 7.3 已经 commit，还没 push

```bash
git commit --amend -m "新的说明"     # 只改说明
git reset --soft HEAD~1             # 撤销提交，改动留在暂存区
git reset HEAD~1                    # 撤销提交，改动留在工作区（推荐）
git reset --hard HEAD~1             # 撤销提交并丢弃改动（危险）
```

### 7.4 已经 push 了

```bash
git revert 提交号        # 生成一个新提交来抵消，安全，团队协作首选
```

> 已经 push 的分支不要用 `reset --hard` 强推，会覆盖别人代码。

### 7.5 误删分支 / 想找回

```bash
git reflog               # 显示 HEAD 的所有移动记录
git switch -c 恢复分支名 提交号
```

---

## 八、`.gitignore` 忽略文件

在仓库根目录建 `.gitignore`：

```gitignore
# Python
__pycache__/
*.pyc
.venv/
venv/
.ipynb_checkpoints/

# 环境变量和密钥
.env
*.key

# 系统和编辑器
.DS_Store
.idea/
.vscode/

# 数据和大文件
data/
*.csv
*.log
```

已经跟踪的文件想改成忽略：

```bash
git rm --cached 文件名
```

---

## 九、看懂 `git log --oneline` 的输出

```
a1b2c3d (HEAD -> main, origin/main, origin/HEAD) 完成登录接口
```

| 标记 | 含义 |
|---|---|
| `HEAD` | 你现在所在的提交位置 |
| `HEAD -> main` | 当前检出的分支是本地 `main` |
| `main` | 本地 main 分支指向这个提交 |
| `origin` | 远程仓库的默认别名 |
| `origin/main` | 本地记录的「远程 main 最新位置」 |
| `origin/HEAD` | 远程仓库的默认分支 |

三者指向同一个提交 = 本地和远程完全同步。

常见的不同步状态：

| 显示 | 含义 | 处理 |
|---|---|---|
| `main` 比 `origin/main` 靠前 | 本地有新提交没推 | `git push` |
| `main` 比 `origin/main` 靠后 | 远程有新提交没拉 | `git pull` |
| `HEAD detached at xxx` | 游离状态，不在任何分支上 | `git switch main` 回去 |

> 注意：`origin/main` 是你本地的一份「远程快照」，`git fetch` 才会更新它，不是实时的。

---

## 十、合并冲突怎么处理

1. `git pull` 或 `git merge` 后出现冲突，`git status` 会列出冲突文件；
2. 打开文件，会看到这种标记：

```
<<<<<<< HEAD
你本地的代码
=======
对方的代码
>>>>>>> 分支名
```

3. 手动改成最终想要的样子，**删掉 `<<<<<<<`、`=======`、`>>>>>>>` 这三行**；
4. 保存后：

```bash
git add 冲突文件
git commit
```

想放弃这次合并，回到合并前：

```bash
git merge --abort
```

---

## 十一、SSH 免密推送（推荐）

```bash
# 1. 生成密钥
ssh-keygen -t ed25519 -C "你的邮箱"
# 连按三次回车

# 2. 复制公钥内容
cat ~/.ssh/id_ed25519.pub

# 3. 粘贴到 GitHub → Settings → SSH and GPG keys → New SSH key

# 4. 验证
ssh -T git@github.com
```

看到 `You've successfully authenticated` 就成功了。

> 只上传 `.pub` 结尾的公钥，私钥（无后缀那个文件）绝对不能泄露。

---

## 十二、常见报错速查

| 报错 | 原因 | 解决 |
|---|---|---|
| `fatal: not a git repository` | 当前目录不是 Git 仓库 | `cd` 到仓库目录，或 `git init` |
| `Please tell me who you are` | 没配用户名邮箱 | 执行第二节的 config 命令 |
| `rejected ... non-fast-forward` | 远程有你本地没有的提交 | 先 `git pull` 再 `git push` |
| `Permission denied (publickey)` | SSH 密钥没配好 | 重新检查公钥是否添加到 GitHub |
| `CONFLICT (content)` | 合并冲突 | 按第十节手动解决 |
| `Your local changes would be overwritten` | 本地有未提交改动 | 先 commit 或 `git stash` |
| `detached HEAD` | 检出了某个提交而不是分支 | `git switch main` |
| `fatal: pathspec did not match` | 文件名写错或路径不对 | 检查路径，或用 `git status` 看实际文件名 |

---

## 十三、临时保存：stash

改了一半不想提交，但要切分支：

```bash
git stash              # 存起来
git stash list         # 看存了哪些
git stash pop          # 取回并删除记录
git stash apply        # 取回但保留记录
git stash drop         # 丢弃
```

---

## 十四、给写 Python 的人的习惯建议

1. **commit 要小而频繁**，一个功能一个提交，别攒一天再提交；
2. **提交前先 `git status` 和 `git diff`**，确认没把密码、密钥、数据文件带进去；
3. **`.venv/`、`__pycache__/`、`.env` 一定写进 `.gitignore`**；
4. **每次 `push` 前先 `pull`**，减少冲突；
5. **不确定命令会干什么，先用 `--dry-run`** 或先查 `git status`；
6. 危险操作前先 `git branch 备份名`，留个后路。

---

## 十五、一页浓缩版

```bash
# 初始化
git init
git remote add origin git@github.com:用户名/仓库名.git

# 日常循环
git status
git add .
git commit -m "说明"
git pull
git push

# 分支
git switch -c 新分支
git switch main
git merge 新分支

# 撤销
git restore 文件           # 丢工作区改动
git restore --staged 文件  # 撤出暂存区
git reset HEAD~1          # 撤销最近一次提交，改动保留
git revert 提交号          # 已推送时用这个

# 查看
git log --oneline
git diff
git reflog
```
> （注：部分内容由豆包 AI 生成）