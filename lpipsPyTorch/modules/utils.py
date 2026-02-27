from collections import OrderedDict
import os
import urllib.error

import torch


def normalize_activation(x, eps=1e-10):
    norm_factor = torch.sqrt(torch.sum(x ** 2, dim=1, keepdim=True))
    return x / (norm_factor + eps)


def get_state_dict(net_type: str = 'alex', version: str = '0.1'):
    # 1. 优先从本地 lpips_weights/ 加载
    _module_dir = os.path.dirname(os.path.abspath(__file__))
    _project_root = os.path.dirname(os.path.dirname(_module_dir))
    local_path = os.path.join(_project_root, 'lpips_weights', f'{net_type}.pth')
    if os.path.exists(local_path):
        try:
            old_state_dict = torch.load(local_path, map_location=None if torch.cuda.is_available() else torch.device('cpu'))
            print(f"[LPIPS] Loaded weights from local: {local_path}")
            new_state_dict = OrderedDict()
            for key, val in old_state_dict.items():
                new_key = key.replace('lin', '').replace('model.', '')
                new_state_dict[new_key] = val
            return new_state_dict
        except Exception as e:
            print(f"[LPIPS] Failed to load local weights: {e}")

    # 2. 从 URL 下载
    url = 'https://raw.githubusercontent.com/richzhang/PerceptualSimilarity/' \
        + f'master/lpips/weights/v{version}/{net_type}.pth'
    try:
        old_state_dict = torch.hub.load_state_dict_from_url(
            url, progress=True,
            map_location=None if torch.cuda.is_available() else torch.device('cpu')
        )
    except (urllib.error.URLError, OSError) as e:
        print(f"[LPIPS] Failed to download weights from {url} ({e}), using random init (offline)")
        return None

    # rename keys
    new_state_dict = OrderedDict()
    for key, val in old_state_dict.items():
        new_key = key.replace('lin', '').replace('model.', '')
        new_state_dict[new_key] = val

    return new_state_dict
