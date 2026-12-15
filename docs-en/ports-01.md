# Browser · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Dify Text Generator](#node-1) | `DifyTextGenerator //Browser` | 2 / 2 | `STRING` |
| [Load Image By URL](#node-2) | `LoadImageByUrl //Browser` | 1 / 1 | `IMAGE` |
| [Select Node Inputs](#node-3) | `SelectInputs //Browser` | 5 / 0 | `INPUT` |
| [Upload To Remote](#node-4) | `UploadToRemote //Browser` | 4 / 3 | Output node |
| [XYZ Plot](#node-5) | `XyzPlot //Browser` | 7 / 1 | Output node |

<a name="node-1"></a>

### Dify Text Generator

Workflow ID `DifyTextGenerator //Browser` · Menu `Browser`

![Dify Text Generator · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dify_api_endpoint` | `STRING` | Text |
| Required | `api_key` | `STRING` | Text |
| Optional | `query` | `STRING` | Text |
| Optional | `inputs_json_str` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-2"></a>

### Load Image By URL

Workflow ID `LoadImageByUrl //Browser` · Menu `Browser`

![Load Image By URL · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `url` | `STRING` | Text |
| Optional | `cache` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-3"></a>

### Select Node Inputs

Workflow ID `SelectInputs //Browser` · Menu `Browser`

![Select Node Inputs · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_1` | `COMBO` | Dropdown |
| Required | `input_2` | `COMBO` | Dropdown |
| Required | `input_3` | `COMBO` | Dropdown |
| Required | `input_4` | `COMBO` | Dropdown |
| Required | `preview` | `STRING` | Text |
| Output 1 | `input_1` | `INPUT` | — |
| Output 2 | `input_2` | `INPUT` | — |
| Output 3 | `input_3` | `INPUT` | — |
| Output 4 | `input_4` | `INPUT` | — |

This node can serve as a workflow output.

<a name="node-4"></a>

### Upload To Remote

Workflow ID `UploadToRemote //Browser` · Menu `Browser`

![Upload To Remote · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `remote_url` | `STRING` | Text |
| Required | `extension` | `COMBO` | Dropdown |
| Required | `quality` | `INT` | 1 to 100 |
| Required | `embed_workflow` | `COMBO` | Dropdown |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `extra` | `STRING` | Connected input |
| Optional | `track_id` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-5"></a>

### XYZ Plot

Workflow ID `XyzPlot //Browser` · Menu `Browser`

![XYZ Plot · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `input_x` | `INPUT` | — |
| Required | `input_y` | `INPUT` | — |
| Required | `value_x` | `STRING` | Text |
| Required | `value_y` | `STRING` | Text |
| Required | `value_z` | `STRING` | Text |
| Required | `output_folder_name` | `STRING` | Text |
| Optional | `input_z` | `INPUT` | — |

This node can serve as a workflow output.

[Node index](nodes.md)
