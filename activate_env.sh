#!/bin/bash
# Relightable3DGaussian 虚拟环境激活脚本

# 使用项目内 torch cache（VGG16 等权重从 torch_weights/ 加载，避免联网下载）
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export TORCH_HOME="$SCRIPT_DIR/torch_hub"

# 激活虚拟环境
source Relightable3DGaussian/bin/activate

# 设置代理（如果需要访问外部网络）
export AO_IP=11.2.150.50
export http_proxy="http://$AO_IP:4346"
export https_proxy="http://$AO_IP:4346"

echo "=========================================="
echo "Relightable3DGaussian 虚拟环境已激活"
echo "=========================================="
echo "Python: $(python --version)"
echo "PyTorch: $(python -c 'import torch; print(torch.__version__)')"
echo "CUDA Available: $(python -c 'import torch; print(torch.cuda.is_available())')"
echo ""
echo "使用 'deactivate' 命令退出虚拟环境"
echo "=========================================="

