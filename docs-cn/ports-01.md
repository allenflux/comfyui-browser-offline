# comfyui-browser · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Dify Text Generator](#node-1) | `DifyTextGenerator //Browser` | 2 / 2 | `STRING` |
| [Load Image By URL](#node-2) | `LoadImageByUrl //Browser` | 1 / 1 | `IMAGE` |
| [Select Node Inputs](#node-3) | `SelectInputs //Browser` | 5 / 0 | `INPUT` |
| [Upload To Remote](#node-4) | `UploadToRemote //Browser` | 4 / 3 | 执行终点 |
| [XYZ Plot](#node-5) | `XyzPlot //Browser` | 7 / 1 | 执行终点 |

<a name="node-1"></a>

### Dify Text Generator

工作流标识 `DifyTextGenerator //Browser`　·　菜单 `Browser`

```mermaid
flowchart LR
    N["Dify Text Generator"]
    A["dify_api_endpoint · STRING<br/>api_key · STRING"] -->|必填| N
    B["query · STRING<br/>inputs_json_str · STRING"] -->|可选| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dify_api_endpoint` | `STRING` | 文本 |
| 必填 | `api_key` | `STRING` | 文本 |
| 可选 | `query` | `STRING` | 文本 |
| 可选 | `inputs_json_str` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-2"></a>

### Load Image By URL

工作流标识 `LoadImageByUrl //Browser`　·　菜单 `Browser`

```mermaid
flowchart LR
    N["Load Image By URL"]
    A["url · STRING"] -->|必填| N
    B["cache · BOOLEAN"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `url` | `STRING` | 文本 |
| 可选 | `cache` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### Select Node Inputs

工作流标识 `SelectInputs //Browser`　·　菜单 `Browser`

```mermaid
flowchart LR
    N["Select Node Inputs"]
    A["input_1 · COMBO<br/>input_2 · COMBO<br/>input_3 · COMBO<br/>input_4 · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["input_1 · INPUT<br/>input_2 · INPUT<br/>input_3 · INPUT<br/>input_4 · INPUT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_1` | `COMBO` | 下拉选项 |
| 必填 | `input_2` | `COMBO` | 下拉选项 |
| 必填 | `input_3` | `COMBO` | 下拉选项 |
| 必填 | `input_4` | `COMBO` | 下拉选项 |
| 必填 | `preview` | `STRING` | 文本 |
| 输出 1 | `input_1` | `INPUT` | — |
| 输出 2 | `input_2` | `INPUT` | — |
| 输出 3 | `input_3` | `INPUT` | — |
| 输出 4 | `input_4` | `INPUT` | — |

可作为工作流执行终点。

<a name="node-4"></a>

### Upload To Remote

工作流标识 `UploadToRemote //Browser`　·　菜单 `Browser`

```mermaid
flowchart LR
    N["Upload To Remote"]
    A["remote_url · STRING<br/>extension · COMBO<br/>quality · INT<br/>embed_workflow · COMBO"] -->|必填| N
    B["images · IMAGE<br/>extra · STRING<br/>track_id · STRING"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `remote_url` | `STRING` | 文本 |
| 必填 | `extension` | `COMBO` | 下拉选项 |
| 必填 | `quality` | `INT` | 1 ～ 100 |
| 必填 | `embed_workflow` | `COMBO` | 下拉选项 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `extra` | `STRING` | 接线输入 |
| 可选 | `track_id` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-5"></a>

### XYZ Plot

工作流标识 `XyzPlot //Browser`　·　菜单 `Browser`

```mermaid
flowchart LR
    N["XYZ Plot"]
    A["images · IMAGE<br/>input_x · INPUT<br/>input_y · INPUT<br/>value_x · STRING<br/>另有 3 项"] -->|必填| N
    B["input_z · INPUT"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `input_x` | `INPUT` | — |
| 必填 | `input_y` | `INPUT` | — |
| 必填 | `value_x` | `STRING` | 文本 |
| 必填 | `value_y` | `STRING` | 文本 |
| 必填 | `value_z` | `STRING` | 文本 |
| 必填 | `output_folder_name` | `STRING` | 文本 |
| 可选 | `input_z` | `INPUT` | — |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)
