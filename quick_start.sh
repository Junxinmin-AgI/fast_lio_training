#!/bin/bash
# Fast-LIO Training 快速启动脚本

set -e

echo "=========================================="
echo "  Fast-LIO Training 快速启动脚本"
echo "=========================================="
echo ""

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查 Docker 是否运行
if ! docker info > /dev/null 2>&1; then
    echo -e "${YELLOW}⚠️  Docker 未运行，请先启动 Docker${NC}"
    exit 1
fi

echo -e "${BLUE}步骤 1/5: 构建 Docker 镜像...${NC}"
docker compose build

echo ""
echo -e "${BLUE}步骤 2/5: 启动容器...${NC}"
docker compose up -d

echo ""
echo -e "${BLUE}步骤 3/5: 等待容器启动...${NC}"
sleep 3

echo ""
echo -e "${BLUE}步骤 4/5: 进入容器并生成示例数据...${NC}"
docker exec -it fast_lio_training bash -c "
    source /opt/ros/jazzy/setup.bash && \
    source /ros2_ws/install/setup.bash && \
    echo '正在生成示例数据...' && \
    ros2 run fast_lio_bringup generate_sample_data
"

echo ""
echo -e "${GREEN}✅ 设置完成！${NC}"
echo ""
echo -e "${BLUE}步骤 5/5: 启动 Fast-LIO...${NC}"
echo ""
echo -e "现在可以运行以下命令启动 Fast-LIO："
echo -e "${YELLOW}docker exec -it fast_lio_training bash${NC}"
echo -e "然后在容器内执行："
echo -e "${YELLOW}source /ros2_ws/install/setup.bash${NC}"
echo -e "${YELLOW}ros2 launch fast_lio_bringup fast_lio_bringup.launch.py bag_path:=/data/fast_lio_sample_bag${NC}"
echo ""
echo -e "${GREEN}🎉 祝您使用愉快！${NC}"

