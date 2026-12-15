# Browser

简体中文 · [English](README.en.md)

## 简介

在画布上按网址载入图片、切换输入并制作 XYZ 参数对照图。

**主要功能**

- 按两轴或三轴参数生成对照图
- 从网址加载图像并切换输入源
- 支持 Dify 文本生成和远程上传

<a name="catalog"></a>

[查看全部 5 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>制作参数对照网格图</summary>

将多组生成结果排成对照图，指定横纵轴参数并填入对应取值。保存网格前检查图像顺序，确保每一格都能对应到实际的生成设置。

相关节点　[XYZ Plot](docs-cn/ports-01.md#node-5)

![制作参数对照网格图](docs-cn/art/workflow.svg)

![XYZ Plot 接线图](docs-cn/art/node-005.svg)

</details>

<details>
<summary>读取控件元数据</summary>

从节点 `#41` 的宽、高、颜色和批次大小四个控件中读取第二项的元数据。

示例节点　[Select Node Inputs](docs-cn/ports-01.md#node-3)

![读取控件元数据](docs-cn/art/node-003.svg)

</details>

## ComfyUI 工作流

[读取控件元数据 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/141-browser-input-metadata.json)

预览文本应包含 `"widget_name": "height"`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-browser-offline@1.0.3 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `XYZ Plot`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-browser-offline

Offline-ready, memory-guarded repackaging of [comfyui-browser](https://github.com/talesofai/comfyui-browser) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`1` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: web/build/_app/immutable/nodes/3.BEouhoXU.js, web/build/index.html; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
