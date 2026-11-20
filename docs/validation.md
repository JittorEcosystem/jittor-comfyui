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
| Ascend | 已验证 |

**官方套件 / Ascend**

- `smoke`：采集 8、通过 8、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `0263e48806e5`

<a id="basic-api-example"></a>

## 基础 HTTP API

上游示例: [`script_examples/basic_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 阻塞 | 固定 Jittor 版本在 cuDNN 可用性查询处启动失败。Jittor 0ab80932e 加兼容候选及 ComfyUI Embedding 初始化补丁后，原客户端在 RTX 4090 上使用完整 SD1.5 权重，独立完成 20 步去噪，并经HTTP history 与 view 接口取回一张 512×512 PNG。启用 --disable-dynamic-vram 和 --cache-none，未命中节点缓存，后端回退 0 次。Slurm 194583。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |

<a id="websockets-api-example"></a>

## WebSocket API

上游示例: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 阻塞 | 固定 Jittor 版本在 cuDNN 可用性查询处启动失败。Jittor 0ab80932e 加兼容候选及 ComfyUI Embedding 初始化补丁后，原客户端在 RTX 4090 上使用完整 SD1.5 权重，独立完成 20 步去噪，并经WebSocket 事件与 HTTP 图像取回取回一张 512×512 PNG。启用 --disable-dynamic-vram 和 --cache-none，未命中节点缓存，后端回退 0 次。Slurm 194583。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |

<a id="websockets-api-example-ws-images"></a>

## WebSocket 图像流

上游示例: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 阻塞 | 固定 Jittor 版本在 cuDNN 可用性查询处启动失败。Jittor 0ab80932e 加兼容候选及 ComfyUI Embedding 初始化补丁后，原客户端在 RTX 4090 上使用完整 SD1.5 权重，独立完成 20 步去噪，并经WebSocket 二进制图像帧取回一张 512×512 PNG。启用 --disable-dynamic-vram 和 --cache-none，未命中节点缓存，后端回退 0 次。Slurm 194583。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
