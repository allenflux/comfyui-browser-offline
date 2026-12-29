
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
import folder_paths


def _download_image(url):
    from urllib.parse import urlsplit
    import requests
    from requests.adapters import Retry
    from .._media_guard import PublicHTTPSAdapter, validate_media_url

    validate_media_url(url, default_port_only=False)
    if urlsplit(url).fragment:
        raise ValueError("图片链接不能包含 URL 片段。")
    with requests.Session() as session:
        session.trust_env = False
        session.mount("https://", PublicHTTPSAdapter(max_retries=Retry(3, backoff_factor=0.1)))
        with session.get(url, timeout=30, stream=True, allow_redirects=False) as response:
            if response.status_code != 200:
                raise ValueError(f"图片请求失败，状态码 {response.status_code}。")
            content = bytearray()
            for chunk in response.iter_content(65536):
                if len(content) + len(chunk) > 32 * 1024 * 1024:
                    raise ValueError("图片超过 32 MiB。")
                content.extend(chunk)
            return content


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

    def run(self, url, cache=True):
        from pathlib import Path
        import tempfile
        from .._offline_paths import checked
        self.url = url
        input_dir = folder_paths.get_input_directory()
        image_path = checked(self.filename(),[input_dir],{".jpg"})
        if cache and os.path.isfile(image_path):
            img = Image.open(image_path)
        else:
            content = _download_image(url)
            img=Image.open(io.BytesIO(content))
            if img.format not in ("JPEG","PNG","GIF","WEBP") or img.width*img.height*getattr(img,"n_frames",1)>64000000:
                raise ValueError("图片格式或像素总量超出限制。")
            if cache:
                with tempfile.NamedTemporaryFile(dir=input_dir,delete=False) as tmp:
                    tmp.write(content)
                try:
                    os.replace(tmp.name,image_path)
                finally:
                    Path(tmp.name).unlink(missing_ok=True)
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
