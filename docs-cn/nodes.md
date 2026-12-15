# Browser · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<a name="group-1"></a>

### Browser

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Dify Text Generator](ports-01.md#node-1) | `DifyTextGenerator //Browser` | 2 / 2 | `STRING` |
| [Load Image By URL](ports-01.md#node-2) | `LoadImageByUrl //Browser` | 1 / 1 | `IMAGE` |
| [Select Node Inputs](ports-01.md#node-3) | `SelectInputs //Browser` | 5 / 0 | `INPUT` |
| [Upload To Remote](ports-01.md#node-4) | `UploadToRemote //Browser` | 4 / 3 | 执行终点 |
| [XYZ Plot](ports-01.md#node-5) | `XyzPlot //Browser` | 7 / 1 | 执行终点 |
