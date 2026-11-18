# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 未验证 |

<a id="basic-api-example"></a>

## 基础 HTTP API

上游示例: [`script_examples/basic_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |
| NVIDIA / CUDA | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |

<a id="websockets-api-example"></a>

## WebSocket API

上游示例: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |
| NVIDIA / CUDA | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |

<a id="websockets-api-example-ws-images"></a>

## WebSocket 图像流

上游示例: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |
| NVIDIA / CUDA | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | ComfyUI 是需要其自身 checkout 与模型文件的应用而非可安装包；本环境没有该 checkout，也没有权重 |
