# comfyui-browser-offline 1.0.4

按 URL 加载图片支持公网 HTTPS 直链。保留缓存、体积与像素限制。Dify 及上传授权不变。

## 历史记录

# Packaging & Hardening Summary — `comfyui-browser-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-browser-offline` |
| Version | `1.0.1` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/talesofai/comfyui-browser` (`unknown`) |
| Python Files Modified | `1` / `13` |
| OOM Preflight Call Sites Guarded | `1` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `0` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `0` |
| Top-Level `PromptServer.instance` Guarded | `0` |
| Remote Web Assets Localized | `web/build/_app/immutable/nodes/3.BEouhoXU.js, web/build/index.html` |
| Built-in Offline Fallbacks | `none required` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |
