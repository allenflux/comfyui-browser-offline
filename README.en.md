# Browser

[简体中文](README.md) · English

## About

Compare generated images in labeled XYZ grids, load images from URLs and route inputs to different branches.

**Features**

- Create comparison grids with two or three parameter axes
- Load images by URL and switch between input sources
- Generate text with Dify and upload results to remote storage

<a name="catalog"></a>

[Browse all 5 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Compare generation settings in a grid</summary>

1. Collect the generated images.
2. Define both plot axes.
3. Enter the corresponding values.
4. Save the comparison grid.

Nodes · [XYZ Plot](docs-en/ports-01.md#node-5)

![Compare generation settings in a grid (Chinese diagram)](docs-cn/art/workflow.svg)

![XYZ Plot wiring diagram](docs-cn/art/node-005.svg)

</details>

<details>
<summary>Inspect widget metadata</summary>

The example reads metadata for the second of four widgets on node `#41`, ordered by width, height, color and batch size.

Example node · [Select Node Inputs](docs-en/ports-01.md#node-3)

![Inspect widget metadata](docs-cn/art/node-003.svg)

</details>

## ComfyUI workflow

[Inspect widget metadata · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/141-browser-input-metadata.json)

The preview should contain `"widget_name": "height"`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-browser-offline@1.0.3 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `XYZ Plot`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [Original documentation](README.md#original)
