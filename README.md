# Relightable 3D Gaussian

基于 3D Gaussian Splatting 的可重光照三维重建项目

## 项目说明

本仓库是 [NJU-3DV/Relightable3DGaussian](https://github.com/NJU-3DV/Relightable3DGaussian) 的个人配置版本，包含了环境配置、训练脚本和推理代码。

## 快速开始

### 1. 克隆仓库

```bash
git clone https://github.com/oxygen0916/graduate.git
cd graduate
```

### 2. 环境配置

推荐使用 conda 创建虚拟环境：

```bash
# 创建环境
conda create -n r3dg python=3.8
conda activate r3dg

# 安装基础依赖
pip install -r requirements_base.txt

# 安装 PyTorch（根据你的 CUDA 版本选择）
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# 编译自定义 CUDA 扩展
cd r3dg-rasterization
python setup.py install
cd ..

cd nvdiffrast
pip install .
cd ..

cd bvh
pip install .
cd ..
```

更多环境配置细节请参考：
- `环境配置总结.txt` - 详细的环境配置说明
- `SETUP_README_CN.md` - 中文配置指南
- `快速开始.md` - 快速开始教程

### 3. 下载预训练权重

由于 GitHub 文件大小限制，模型权重需要单独下载。

#### 方法1：自动下载（推荐）

```bash
# 下载 VGG 权重（用于 LPIPS 损失）
python -c "
import torch
import torchvision

# 下载 VGG16 权重
model = torchvision.models.vgg16(pretrained=True)
torch.save(model.state_dict(), 'torch_weights/vgg16-397923af.pth')
print('VGG16 权重下载完成！')
"

# 或使用 torch.hub
mkdir -p torch_hub/hub/checkpoints
python -c "
import torch
torch.hub.load_state_dict_from_url(
    'https://download.pytorch.org/models/vgg16-397923af.pth',
    model_dir='torch_hub/hub/checkpoints'
)
"
```

#### 方法2：手动下载

1. 下载 VGG16 权重：
   - URL: https://download.pytorch.org/models/vgg16-397923af.pth
   - 放置位置: `torch_weights/vgg16-397923af.pth`

2. LPIPS 权重：
   - URL: https://github.com/richzhang/PerceptualSimilarity/raw/master/lpips/weights/v0.1/vgg.pth
   - 放置位置: `lpips_weights/vgg.pth`

### 4. 准备数据集

参考原项目说明下载和准备数据集：
- DTU Dataset
- NeRF Synthetic Dataset
- Tanks and Temples

### 5. 训练

```bash
# DTU 数据集训练示例
bash script/run_dtu.sh

# 或使用自定义配置
python train.py \
    --source_path <数据路径> \
    --model_path <输出路径> \
    --iterations 50000
```

### 6. 推理/测试

```bash
# 运行评估
python eval_nvs.py \
    --model_path <模型路径> \
    --source_path <数据路径>

# 重光照评估
python eval_relighting_syn4.py \
    --model_path <模型路径> \
    --source_path <数据路径>
```

## 文件结构

```
graduate/
├── README.md                    # 本文件
├── requirements_base.txt        # 基础依赖
├── environment.yml              # Conda 环境配置
├── 环境配置总结.txt             # 详细环境配置
├── 快速开始.md                  # 快速开始指南
├── SETUP_README_CN.md          # 安装说明
├── train.py                     # 训练脚本
├── eval_nvs.py                  # 新视角合成评估
├── eval_relighting_syn4.py     # 重光照评估
├── script/                      # 训练脚本
│   ├── run_dtu.sh
│   ├── run_nerf.sh
│   └── ...
├── scene/                       # 场景处理
├── gaussian_renderer/           # 渲染器
├── r3dg-rasterization/         # 光栅化模块
├── nvdiffrast/                 # 可微分渲染
└── bvh/                        # BVH 加速结构
```

## 注意事项

### 缺失的大文件

以下文件由于 GitHub 限制未包含在仓库中，需要单独下载：

1. **模型权重** (`torch_weights/`, `lpips_weights/`)
   - 请按照上述"下载预训练权重"部分的说明下载

2. **训练输出** (`output/`)
   - 训练过程中会自动生成
   - 如果你有已训练好的模型，需要手动放置

3. **数据集** (`datasets/`)
   - 需要自行下载和准备

### GPU 要求

- 推荐使用 NVIDIA GPU，至少 8GB 显存
- 训练大场景可能需要 24GB 或更大显存

## 原项目链接

- 官方仓库: https://github.com/NJU-3DV/Relightable3DGaussian
- 论文: [Relightable 3D Gaussian: Real-time Point Cloud Relighting with BRDF Decomposition and Ray Tracing]

## 许可证

本项目遵循原项目的许可证，详见 [LICENSE](LICENSE.md)

## 问题反馈

如有问题，请提 Issue 或参考原项目文档。

## 更新日志

详见 `更新日志.txt`

---

**最后更新**: 2026-02-27
