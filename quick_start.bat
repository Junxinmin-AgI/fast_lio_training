@echo off
REM Fast-LIO Training 快速启动脚本 (Windows)

echo ==========================================
echo   Fast-LIO Training 快速启动脚本
echo ==========================================
echo.

echo 步骤 1/5: 构建 Docker 镜像...
docker compose build
if errorlevel 1 (
    echo 错误: Docker 构建失败
    pause
    exit /b 1
)

echo.
echo 步骤 2/5: 启动容器...
docker compose up -d
if errorlevel 1 (
    echo 错误: 容器启动失败
    pause
    exit /b 1
)

echo.
echo 步骤 3/5: 等待容器启动...
timeout /t 3 /nobreak > nul

echo.
echo 步骤 4/5: 进入容器并生成示例数据...
docker exec -it fast_lio_training bash -c "source /opt/ros/jazzy/setup.bash && source /ros2_ws/install/setup.bash && echo '正在生成示例数据...' && ros2 run fast_lio_bringup generate_sample_data"
if errorlevel 1 (
    echo 警告: 数据生成可能失败，但容器已启动
)

echo.
echo ✅ 设置完成！
echo.
echo 步骤 5/5: 启动 Fast-LIO...
echo.
echo 现在可以运行以下命令启动 Fast-LIO：
echo docker exec -it fast_lio_training bash
echo 然后在容器内执行：
echo source /ros2_ws/install/setup.bash
echo ros2 launch fast_lio_bringup fast_lio_bringup.launch.py bag_path:=/data/fast_lio_sample_bag
echo.
echo 🎉 祝您使用愉快！
pause

