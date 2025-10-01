# Git 使用指南 - 更新代码到仓库

本指南将帮助您理解和使用 Git 来更新您的代码到远程仓库。

## 📚 Git 基础概念

### 工作区、暂存区和版本库

- **工作区 (Working Directory)**: 您实际编辑文件的目录
- **暂存区 (Staging Area/Index)**: 临时保存即将提交的更改
- **本地仓库 (Local Repository)**: 本地的版本历史
- **远程仓库 (Remote Repository)**: 托管在服务器上的版本历史（如 GitHub, GitLab）

```
工作区 → (git add) → 暂存区 → (git commit) → 本地仓库 → (git push) → 远程仓库
```

## 🔧 常用 Git 命令

### 1. 查看当前状态

```bash
# 查看工作区状态，显示哪些文件被修改、新增或删除
git status

# 简洁版本
git status -s
```

**输出说明**:
- `M` 修改的文件
- `A` 新增的文件
- `D` 删除的文件
- `??` 未跟踪的文件

### 2. 查看修改内容

```bash
# 查看工作区中尚未暂存的修改
git diff

# 查看已暂存的修改（将要提交的内容）
git diff --staged

# 查看某个文件的修改
git diff Dockerfile
```

### 3. 添加文件到暂存区

```bash
# 添加单个文件
git add Dockerfile

# 添加多个文件
git add file1.py file2.py

# 添加当前目录下所有修改的文件
git add .

# 添加所有修改（包括删除的文件）
git add -A

# 交互式添加（可以选择添加文件的部分内容）
git add -p
```

### 4. 提交更改

```bash
# 提交暂存区的内容到本地仓库
git commit -m "提交说明"

# 提交时显示详细的 diff 信息
git commit -v

# 修改上一次提交（未 push 前）
git commit --amend -m "新的提交说明"

# 快捷提交（跳过 add 步骤，仅对已跟踪的文件有效）
git commit -am "提交说明"
```

**提交信息最佳实践**:
```bash
# 好的提交信息示例
git commit -m "feat: 添加示例数据生成工具"
git commit -m "fix: 修复 Dockerfile 中的 ROS 版本错误"
git commit -m "docs: 更新 README 添加数据生成说明"
git commit -m "refactor: 重构 bag_trigger_node 提高可读性"

# 提交类型前缀
# feat: 新功能
# fix: 修复 bug
# docs: 文档更新
# style: 代码格式调整（不影响功能）
# refactor: 重构代码
# test: 添加测试
# chore: 构建/工具链更新
```

### 5. 查看提交历史

```bash
# 查看提交历史
git log

# 单行显示
git log --oneline

# 显示最近 5 条
git log -5

# 图形化显示分支
git log --oneline --graph --all

# 查看某个文件的修改历史
git log -- Dockerfile
```

### 6. 推送到远程仓库

```bash
# 推送到远程仓库的 main 分支
git push origin main

# 首次推送时设置上游分支
git push -u origin main

# 推送所有分支
git push --all

# 强制推送（慎用！会覆盖远程历史）
git push --force
# 或更安全的版本（如果远程有新提交会拒绝）
git push --force-with-lease
```

### 7. 从远程仓库拉取更新

```bash
# 拉取并合并远程更新
git pull origin main

# 拉取但使用 rebase 而不是 merge
git pull --rebase origin main

# 仅拉取不合并
git fetch origin
```

## 📝 本次更新完整流程

基于您的情况（已经上传过一版，现在要更新），以下是完整步骤：

### 步骤 1: 查看当前修改

```bash
# 进入项目目录
cd /path/to/fast_lio_training

# 查看修改状态
git status

# 查看具体修改内容
git diff
```

### 步骤 2: 暂存所有修改

```bash
# 添加所有修改的文件到暂存区
git add .

# 再次确认暂存的内容
git status
```

### 步骤 3: 提交修改

```bash
# 提交修改，写一个清晰的说明
git commit -m "升级到 ROS2 Jazzy 并添加示例数据生成工具

- 将 Dockerfile 从 Humble 升级到 Jazzy
- 添加 generate_sample_data.py 生成模拟传感器数据
- 更新 README.md 添加数据生成说明
- 添加 Git 使用指南文档"
```

### 步骤 4: 推送到远程仓库

```bash
# 推送到远程仓库
git push origin main

# 如果远程仓库有新的提交，需要先拉取
git pull origin main
# 解决可能的冲突后再推送
git push origin main
```

## 🔄 常见场景

### 场景 1: 撤销工作区的修改

```bash
# 撤销单个文件的修改（恢复到最后一次提交的状态）
git checkout -- Dockerfile

# 撤销所有修改
git checkout -- .

# 或使用更新的命令
git restore Dockerfile
git restore .
```

### 场景 2: 撤销暂存区的文件

```bash
# 将文件从暂存区移除，但保留工作区的修改
git reset HEAD Dockerfile

# 或使用更新的命令
git restore --staged Dockerfile
```

### 场景 3: 回退提交

```bash
# 撤销最后一次提交，保留修改在工作区
git reset --soft HEAD~1

# 撤销最后一次提交，修改回到未暂存状态
git reset HEAD~1

# 撤销最后一次提交，完全丢弃修改（危险！）
git reset --hard HEAD~1
```

### 场景 4: 查看远程仓库信息

```bash
# 查看远程仓库
git remote -v

# 查看远程分支
git branch -r

# 查看所有分支
git branch -a
```

### 场景 5: 分支操作

```bash
# 创建新分支
git branch feature-xyz

# 切换分支
git checkout feature-xyz

# 创建并切换（快捷方式）
git checkout -b feature-xyz

# 合并分支到当前分支
git merge feature-xyz

# 删除分支
git branch -d feature-xyz
```

## 🆘 常见问题

### 问题 1: 推送被拒绝

```bash
# 错误信息: ! [rejected] main -> main (fetch first)
# 原因: 远程仓库有新的提交

# 解决方案 1: 先拉取再推送
git pull origin main
git push origin main

# 解决方案 2: 使用 rebase（保持线性历史）
git pull --rebase origin main
git push origin main
```

### 问题 2: 合并冲突

```bash
# 当拉取时出现冲突，手动编辑冲突文件
# 冲突标记如下：
# <<<<<<< HEAD
# 你的修改
# =======
# 远程的修改
# >>>>>>> origin/main

# 编辑文件解决冲突后
git add 冲突文件
git commit -m "解决合并冲突"
git push origin main
```

### 问题 3: 忘记添加 .gitignore

```bash
# 创建 .gitignore 文件
cat > .gitignore << EOF
# Python
__pycache__/
*.pyc
*.pyo
*.egg-info/
.pytest_cache/

# ROS2
ros2_ws/build/
ros2_ws/install/
ros2_ws/log/

# Docker
*.db3

# IDE
.vscode/
.idea/
*.swp

# 其他
.DS_Store
EOF

# 如果已经提交了不该提交的文件
git rm -r --cached ros2_ws/build/
git commit -m "移除不必要的文件"
git push origin main
```

## 📌 快速参考卡

```bash
# 日常工作流
git status              # 查看状态
git add .               # 添加所有修改
git commit -m "说明"    # 提交
git push origin main    # 推送

# 查看历史
git log --oneline       # 查看提交历史
git diff                # 查看修改

# 撤销操作
git restore 文件名      # 撤销工作区修改
git restore --staged 文件名  # 取消暂存
git reset HEAD~1        # 撤销最后一次提交

# 远程操作
git pull origin main    # 拉取更新
git push origin main    # 推送更新
git remote -v           # 查看远程仓库
```

## 🎓 学习资源

- [Git 官方文档](https://git-scm.com/doc)
- [GitHub Git 速查表](https://training.github.com/downloads/zh_CN/github-git-cheat-sheet/)
- [Pro Git 书籍（中文版）](https://git-scm.com/book/zh/v2)
- [Learn Git Branching](https://learngitbranching.js.org/?locale=zh_CN) - 交互式学习
- [廖雪峰 Git 教程](https://www.liaoxuefeng.com/wiki/896043488029600)

## ✅ 最佳实践

1. **提交前先查看**: 使用 `git status` 和 `git diff` 确认修改
2. **提交信息要清晰**: 说明"做了什么"和"为什么做"
3. **小步提交**: 每次只提交相关的修改，不要把多个功能混在一起
4. **经常推送**: 定期推送到远程仓库，避免丢失工作
5. **拉取后再推送**: 推送前先拉取最新代码，避免冲突
6. **使用分支**: 开发新功能时创建分支，稳定后再合并到主分支
7. **不要提交敏感信息**: 密码、密钥等不要提交到仓库
8. **使用 .gitignore**: 排除不需要版本控制的文件

---

祝您 Git 使用愉快！ 🎉

