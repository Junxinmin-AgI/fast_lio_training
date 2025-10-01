# Git 更新命令 - 快速参考

## 🚀 本次更新到 Git 的完整命令

在项目根目录打开终端（PowerShell 或 CMD），然后按顺序执行以下命令：

### 第一步：查看当前状态

```bash
git status
```

**预期输出**: 会显示所有修改、新增和删除的文件

### 第二步：查看具体修改（可选）

```bash
# 查看所有修改的详细内容
git diff

# 查看某个特定文件的修改
git diff Dockerfile
```

### 第三步：添加所有修改到暂存区

```bash
git add .
```

或者单独添加文件：

```bash
git add Dockerfile
git add README.md
git add GIT_GUIDE.md
git add .gitignore
git add ros2_ws/src/fast_lio_bringup/
git add quick_start.sh
git add quick_start.bat
```

### 第四步：确认暂存内容

```bash
git status
```

**预期输出**: 所有文件应显示为绿色（已暂存）

### 第五步：提交到本地仓库

```bash
git commit -m "升级到 ROS2 Jazzy 并添加示例数据生成工具

主要更新：
- 将 Dockerfile 从 Humble 升级到 Jazzy
- 添加 generate_sample_data.py 用于生成模拟传感器数据
- 新增快速启动脚本 (quick_start.sh/bat)
- 更新 README.md 添加详细的使用说明
- 添加 Git 使用指南和快速参考文档
- 添加 .gitignore 文件排除不必要的文件

功能说明：
- 用户可以直接在虚拟机中生成测试用的 Fast-LIO rosbag 数据
- 数据包含 200Hz IMU 数据和 10Hz 激光雷达点云数据
- 支持一键启动和配置"
```

### 第六步：推送到远程仓库

```bash
# 如果远程分支是 main
git push origin main

# 如果远程分支是 master
git push origin master

# 如果不确定，先查看远程分支
git branch -r
```

### 如果推送被拒绝（远程有更新）

```bash
# 先拉取远程更新
git pull origin main --rebase

# 如果有冲突，解决后执行
git add .
git rebase --continue

# 再次推送
git push origin main
```

---

## 📝 查看结果

推送成功后，访问您的 Git 仓库网页（GitHub/GitLab/Gitee），应该能看到最新的提交。

### 验证命令

```bash
# 查看最近的提交
git log --oneline -5

# 查看远程仓库状态
git remote -v

# 确认本地和远程是否同步
git status
```

**如果显示 "Your branch is up to date with 'origin/main'"，说明更新成功！**

---

## 🔧 常用辅助命令

```bash
# 查看提交历史（漂亮格式）
git log --graph --oneline --decorate --all

# 查看某个文件的修改历史
git log --follow -- Dockerfile

# 查看最后一次提交的详细内容
git show HEAD

# 查看远程仓库信息
git remote show origin
```

---

## ⚠️ 注意事项

1. **首次推送**: 如果是首次推送新分支，使用 `git push -u origin main`
2. **分支名称**: 确认您的主分支名称是 `main` 还是 `master`
3. **权限问题**: 确保您有推送权限，可能需要配置 SSH 密钥或访问令牌
4. **网络问题**: 如果在国内访问 GitHub 慢，可以使用镜像或代理

---

## 📚 需要更详细的说明？

请查看 `GIT_GUIDE.md` 文件，里面有完整的 Git 学习指南和最佳实践！

---

✅ **完成以上步骤后，您的代码就成功更新到 Git 仓库了！**

