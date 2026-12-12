
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_1cfb0628ea'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import hashlib
import os
import io
from PIL import Image, ImageSequence, ImageOps
import numpy as np
import torch
from ..utils import http_client


import folder_paths

class LoadImageByUrl:
    CATEGORY = "Browser"

    RETURN_TYPES = ("IMAGE", )
    RETURN_NAMES = ("IMAGE", )

    FUNCTION = "run"

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "url": ["STRING", {}],
            },
            "optional": {
                "cache": ["BOOLEAN", {"default": True}],
            },
        }


    def __init__(self):
        self.url = ""

    def filename(self):
        return hashlib.md5(self.url.encode()).hexdigest()[:48] + '.jpg'

    def download_by_url(self):
        input_dir = folder_paths.get_input_directory()
        res = http_client().get(self.url)
        if res.status_code == 200:
            download_path = os.path.join(input_dir, self.filename())
            with open(download_path, 'wb') as file:
                file.write(res.content)
            return res.content
        else:
            raise ValueError(f"Failed to load image from {self.url}: {res.status_code} {res.text}")

    def run(self, url, cache=True):
        self.url = url
        input_dir = folder_paths.get_input_directory()
        image_path = os.path.join(input_dir, self.filename())
        if cache == False or not os.path.isfile(image_path):
            img = Image.open(io.BytesIO(self.download_by_url())) 
        else:
            img = Image.open(image_path)
        output_images = []
        for i in ImageSequence.Iterator(img):
            i = ImageOps.exif_transpose(i)
            image = i.convert("RGB")
            image = np.array(image).astype(np.float32) / 255.0
            image = torch.from_numpy(image)[None,]
            output_images.append(image)

        if len(output_images) > 1:
            output_image = _om.guarded_cat(output_images, dim=0)
        else:
            output_image = output_images[0]

        return (output_image, )
