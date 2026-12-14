<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="Browser · 用网格图对比不同参数下的生成效果"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/141-browser-input-metadata.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

在画布上按网址载入图片、切换输入并制作 XYZ 参数对照图。接入 Dify 或远程存储后，还可生成文本或上传结果。

## 使用示例

![准备多组生成结果 → 指定横纵轴参数 → 填入对应参数值 → 保存网格对照图](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.3**　·　**5** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-browser-offline@1.0.3 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Dify Text Generator**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Dify Text Generator](docs-cn/ports-01.md#node-1) | `DifyTextGenerator //Browser` | 2 / 2 | `STRING` |
| [Load Image By URL](docs-cn/ports-01.md#node-2) | `LoadImageByUrl //Browser` | 1 / 1 | `IMAGE` |
| [Select Node Inputs](docs-cn/ports-01.md#node-3) | `SelectInputs //Browser` | 5 / 0 | `INPUT` |
| [Upload To Remote](docs-cn/ports-01.md#node-4) | `UploadToRemote //Browser` | 4 / 3 | 执行终点 |
| [XYZ Plot](docs-cn/ports-01.md#node-5) | `XyzPlot //Browser` | 7 / 1 | 执行终点 |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
