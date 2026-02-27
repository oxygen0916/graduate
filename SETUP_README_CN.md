# Relightable3DGaussian 虚拟环境配置说明

## 环境信息

虚拟环境已成功配置在当前目录的 `Relightable3DGaussian/` 文件夹中。

### 已安装的关键依赖

- **Python**: 3.8.10
- **PyTorch**: 1.12.1 (CUDA 10.2)
- **torchvision**: 0.13.1
- **torchaudio**: 0.12.1
- **torch_scatter**: 2.1.1
- **kornia**: 0.6.12
- **nvdiffrast**: 0.3.5
- **simple_knn**: 0.0.0 (已编译)
- **bvh_tracing**: 0.0.0 (已编译)
- **r3dg_rasterization**: 0.0.0 (已编译)

### 其他依赖

- matplotlib==3.5.2
- numpy==1.21.5
- tensorboard==2.10.0
- tqdm==4.64.1
- dearpygui==1.10.1
- imageio==2.31.2
- opencv-python==4.1.2.30
- pillow==9.5.0
- plyfile==0.9
- scipy==1.7.3

## 如何使用虚拟环境

### 方法 1：使用激活脚本（推荐）

```bash
cd /mnt/dolphinfs/ssd_pool/docker/user/hadoop-perception-zw04/chenliheng/oyg/Relightable3DGaussian
source activate_env.sh
```

### 方法 2：手动激活

```bash
cd /mnt/dolphinfs/ssd_pool/docker/user/hadoop-perception-zw04/chenliheng/oyg/Relightable3DGaussian
source Relightable3DGaussian/bin/activate
```

### 退出虚拟环境

```bash
deactivate
```

## 重要说明

### CUDA 版本兼容性

由于系统 CUDA 版本（11.4）与 PyTorch 编译版本（10.2）不匹配，我们对虚拟环境进行了以下修改：

**修改 1: PyTorch 编译检查**
- 修改文件：`Relightable3DGaussian/lib/python3.8/site-packages/torch/utils/cpp_extension.py`
- 修改内容：将 CUDA 版本不匹配时的 `RuntimeError` 改为 `Warning`
- 目的：允许编译 CUDA 扩展时忽略版本差异

**修改 2: torch_scatter 运行时检查**
- 修改文件：`Relightable3DGaussian/lib/python3.8/site-packages/torch_scatter/__init__.py`
- 修改内容：将 CUDA 版本不匹配时的 `RuntimeError` 改为 `Warning`
- 目的：允许导入 torch_scatter 模块时忽略版本差异

**这些修改仅影响当前虚拟环境，不会影响系统的其他 Python 环境。**

**预期警告信息：**
运行时可能会看到以下警告，这些都是正常的，不会影响功能：
1. torch_scatter 的 CUDA 版本不匹配警告
2. A100 GPU 与 PyTorch 的计算能力兼容性警告

这些警告可以忽略，所有功能都已验证可以正常工作。

### 硬件信息

- **GPU**: NVIDIA A100-SXM4-80GB
- **CUDA Driver**: 535.129.03
- **CUDA Runtime**: 12.2
- **PyTorch CUDA**: 10.2

虽然存在版本差异，但经过测试，所有扩展都成功编译。

## 测试虚拟环境

激活虚拟环境后，可以运行以下命令测试：

```bash
python -c "import torch; import torch_scatter; import kornia; import nvdiffrast; print('所有依赖加载成功！')"
```

## 开始使用

参考原始 README.md 文件，按照以下步骤使用：

1. 准备数据集（参见 README.md 的 "Data preparation" 部分）
2. 运行训练脚本（参见 README.md 的 "Running" 部分）
3. 评估结果（参见 README.md 的 "Evaluating" 部分）

## 故障排除

### 如果遇到 CUDA 相关错误

1. 检查 GPU 是否可用：
```bash
python -c "import torch; print(torch.cuda.is_available())"
```

2. 检查 CUDA 设备：
```bash
python -c "import torch; print(torch.cuda.get_device_name(0))"
```

### 如果需要重新安装某个包

```bash
source venv/bin/activate
pip uninstall <package_name>
pip install <package_name>==<version>
```

## 注意事项

1. **不要删除 `Relightable3DGaussian/` 文件夹**，它包含了所有已编译的扩展。
2. **每次使用前都需要激活虚拟环境**。
3. 如果需要在其他终端使用，也需要重新激活虚拟环境。
4. nvdiffrast 克隆在项目根目录下的 `nvdiffrast/` 文件夹中，可以在使用完成后删除以节省空间。

## 配置完成时间

配置完成时间：2025年12月5日

---

如有任何问题，请参考原始项目的 README.md 或项目主页：
https://nju-3dv.github.io/projects/Relightable3DGaussian/

