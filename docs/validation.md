# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 通过 |

**官方套件 / Ascend**

- `smoke`：采集 8、通过 8、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `0263e48806e5`

<a id="basic-api-example"></a>

## 基础 HTTP API

上游示例: [`script_examples/basic_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 通过 | official suite script_examples/basic_api_example.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 1 张 Ascend 910B3 上，未经修改的固定 ComfyUI 源码搭配本地 Jittor 候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 和校验过哈希的官方 SD 1.5 权重，以零回退完成 20 步生成。修复使 Embedding 构造过程调用子类 reset_parameters，原生 PyTorch 对照也通过。固定 Jittor 版本启用严格回退策略启动同一服务时，因缺少 torch.backends.cudnn.is_available 在启动阶段退出，尚未接收客户端请求。REST 请求保存了 512×512 PNG。 |

运行记录见 [support/results.json](../support/results.json) 中的 `basic-api-example:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="websockets-api-example"></a>

## WebSocket API

上游示例: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 通过 | official suite script_examples/websockets_api_example.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 1 张 Ascend 910B3 上，未经修改的固定 ComfyUI 源码搭配本地 Jittor 候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 和校验过哈希的官方 SD 1.5 权重，以零回退完成 20 步生成。修复使 Embedding 构造过程调用子类 reset_parameters，原生 PyTorch 对照也通过。固定 Jittor 版本启用严格回退策略启动同一服务时，因缺少 torch.backends.cudnn.is_available 在启动阶段退出，尚未接收客户端请求。WebSocket 收到完成事件，并通过 HTTP 读取和校验了 512×512 PNG。此请求复用了同一服务进程中的相同工作流缓存。 |

运行记录见 [support/results.json](../support/results.json) 中的 `websockets-api-example:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="websockets-api-example-ws-images"></a>

## WebSocket 图像流

上游示例: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 通过 | official suite script_examples/websockets_api_example_ws_images.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 1 张 Ascend 910B3 上，未经修改的固定 ComfyUI 源码搭配本地 Jittor 候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 和校验过哈希的官方 SD 1.5 权重，以零回退完成 20 步生成。修复使 Embedding 构造过程调用子类 reset_parameters，原生 PyTorch 对照也通过。固定 Jittor 版本启用严格回退策略启动同一服务时，因缺少 torch.backends.cudnn.is_available 在启动阶段退出，尚未接收客户端请求。启用上游附带的 SaveImageWebsocket 节点，客户端另用不同种子运行一次，实际接收并校验了 512×512 PNG。 |

运行记录见 [support/results.json](../support/results.json) 中的 `websockets-api-example-ws-images:cuda`（`python tools/run_upstream_tests.py` 生成）。
