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
| NVIDIA / CUDA | 阻塞 | 锁定框架在 cuDNN 可用性查询时停止。 对锁定版单独补齐启动和模型加载所需接口后，原版 HTTP 工作流进入 SD1.5 去噪，首个交叉注意力因 Q/K/V dtype 不一致而停止。作业 196076。 [验证记录](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051450633) 基于 10ba0dd8 并加入 Jittor #18221 和 #18222 后，RTX 4090 上运行原版 ComfyUI 服务端与该官方客户端。使用完整 SD1.5 权重，关闭缓存后独立运行 20 步去噪并返回 512×512 PNG，后端回退 0 次。作业 194978。 锁定版修复候选通过官方 FP32 选项完成三个原版客户端，均返回 512×512 PNG，Jittor CUDA 回退 0 次。原生对照 PSNR 为 10.52 dB。固定为同一份原生初始噪声的诊断复跑达到 57.50 dB。作业 196085、196093、196104。 [FP32 原始输出](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051713995) [固定噪声对拍](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051854935) 集成候选使用原版种子与官方 FP32 选项完成三个客户端，PSNR 为 53.57 dB，CUDA 回退 0 次。作业 196105。 [集成 FP32 记录](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051914586) 默认混合精度下，原版 basic 请求定位到 UNet 首层 Conv2d 构造忽略 FP16，使首个卷积从 FP16 输入、FP32 权重得到 FP32，交叉注意力的 Q 因而与 K/V 异型。回移已集成的构造 dtype 处理后，真实 SD1.5 权重经加载和迁移保留 FP16，独立卷积相对原生最大绝对差 0.001953125，CUDA 回退 0 次。三客户端默认精度复验作业 196712。 [类型复现及修复证据](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057486479) 构造类型与元组缩放补丁组合后，三个原版客户端均在 RTX 4090 按默认 FP16 UNet 和 BF16 VAE 完成 20 步，生成 512×512 PNG，无缓存节点和 CUDA 回退。同提示词对原生图像 PSNR 10.52 dB，共享原生初始噪声的独立对照为 46.97 dB，集成框架的原版默认输入为 46.98 dB。作业 196755、196802、194978。 [默认精度](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057796548) [初始噪声对照](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057821794) 作业 194978 的包与基于 10ba0dd8 加入 #18221 的 9a7a8849f 和 #18222 的 68f2ba91e 后的 1,501 个实现及构建文件一致，两个补丁的摘要匹配。 [评审提交核对](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7083960285) 基于 Jittor 主线 adf3cd45e 移植 channels-last 3D 和 Embedding 初始化钩子后，本原版客户端在 RTX 4090 上用完整 SD1.5 权重和默认 FP16 UNet、BF16 VAE 完成 20 步去噪，返回 512×512 PNG。缓存节点和 CUDA 回退均为 0。同种子原生对照 PSNR 为 46.21 dB。作业 199558。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 1 张 Ascend 910B3 上，未经修改的固定 ComfyUI 源码搭配本地 Jittor 候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 和校验过哈希的官方 SD 1.5 权重，以零回退完成 20 步生成。修复使 Embedding 构造过程调用子类 reset_parameters，原生 PyTorch 对照也通过。固定 Jittor 版本启用严格回退策略启动同一服务时，因缺少 torch.backends.cudnn.is_available 在启动阶段退出，尚未接收客户端请求。REST 请求保存了 512×512 PNG。 |

<a id="websockets-api-example"></a>

## WebSocket API

上游示例: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在 cuDNN 可用性查询时停止。 对锁定版单独补齐启动和模型加载所需接口后，原版 HTTP 工作流进入 SD1.5 去噪，首个交叉注意力因 Q/K/V dtype 不一致而停止。作业 196076。 [验证记录](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051450633) 基于 10ba0dd8 并加入 Jittor #18221 和 #18222 后，RTX 4090 上运行原版 ComfyUI 服务端与该官方客户端。使用完整 SD1.5 权重，关闭缓存后独立运行 20 步去噪并返回 512×512 PNG，后端回退 0 次。作业 194978。 锁定版修复候选通过官方 FP32 选项完成三个原版客户端，均返回 512×512 PNG，Jittor CUDA 回退 0 次。原生对照 PSNR 为 10.52 dB。固定为同一份原生初始噪声的诊断复跑达到 57.50 dB。作业 196085、196093、196104。 [FP32 原始输出](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051713995) [固定噪声对拍](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051854935) 集成候选使用原版种子与官方 FP32 选项完成三个客户端，PSNR 为 53.57 dB，CUDA 回退 0 次。作业 196105。 [集成 FP32 记录](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051914586) 默认混合精度下，原版 basic 请求定位到 UNet 首层 Conv2d 构造忽略 FP16，使首个卷积从 FP16 输入、FP32 权重得到 FP32，交叉注意力的 Q 因而与 K/V 异型。回移已集成的构造 dtype 处理后，真实 SD1.5 权重经加载和迁移保留 FP16，独立卷积相对原生最大绝对差 0.001953125，CUDA 回退 0 次。三客户端默认精度复验作业 196712。 [类型复现及修复证据](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057486479) 构造类型与元组缩放补丁组合后，三个原版客户端均在 RTX 4090 按默认 FP16 UNet 和 BF16 VAE 完成 20 步，生成 512×512 PNG，无缓存节点和 CUDA 回退。同提示词对原生图像 PSNR 10.52 dB，共享原生初始噪声的独立对照为 46.97 dB，集成框架的原版默认输入为 46.98 dB。作业 196755、196802、194978。 [默认精度](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057796548) [初始噪声对照](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057821794) 作业 194978 的包与基于 10ba0dd8 加入 #18221 的 9a7a8849f 和 #18222 的 68f2ba91e 后的 1,501 个实现及构建文件一致，两个补丁的摘要匹配。 [评审提交核对](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7083960285) 基于 Jittor 主线 adf3cd45e 移植 channels-last 3D 和 Embedding 初始化钩子后，本原版客户端在 RTX 4090 上用完整 SD1.5 权重和默认 FP16 UNet、BF16 VAE 完成 20 步去噪，返回 512×512 PNG。缓存节点和 CUDA 回退均为 0。同种子原生对照 PSNR 为 46.21 dB。作业 199558。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 1 张 Ascend 910B3 上，未经修改的固定 ComfyUI 源码搭配本地 Jittor 候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 和校验过哈希的官方 SD 1.5 权重，以零回退完成 20 步生成。修复使 Embedding 构造过程调用子类 reset_parameters，原生 PyTorch 对照也通过。固定 Jittor 版本启用严格回退策略启动同一服务时，因缺少 torch.backends.cudnn.is_available 在启动阶段退出，尚未接收客户端请求。WebSocket 收到完成事件，并通过 HTTP 读取和校验了 512×512 PNG。此请求复用了同一服务进程中的相同工作流缓存。 |

<a id="websockets-api-example-ws-images"></a>

## WebSocket 图像流

上游示例: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 阻塞 | 官方 execution_test 套件已在 Ascend 上 8/8 通过；示例任务仍需要运行中的 ComfyUI 服务与模型文件 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在 cuDNN 可用性查询时停止。 对锁定版单独补齐启动和模型加载所需接口后，原版 HTTP 工作流进入 SD1.5 去噪，首个交叉注意力因 Q/K/V dtype 不一致而停止。作业 196076。 [验证记录](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051450633) 基于 10ba0dd8 并加入 Jittor #18221 和 #18222 后，RTX 4090 上运行原版 ComfyUI 服务端与该官方客户端。使用完整 SD1.5 权重，关闭缓存后独立运行 20 步去噪并返回 512×512 PNG，后端回退 0 次。作业 194978。 锁定版修复候选通过官方 FP32 选项完成三个原版客户端，均返回 512×512 PNG，Jittor CUDA 回退 0 次。原生对照 PSNR 为 10.52 dB。固定为同一份原生初始噪声的诊断复跑达到 57.50 dB。作业 196085、196093、196104。 [FP32 原始输出](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051713995) [固定噪声对拍](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051854935) 集成候选使用原版种子与官方 FP32 选项完成三个客户端，PSNR 为 53.57 dB，CUDA 回退 0 次。作业 196105。 [集成 FP32 记录](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051914586) 默认混合精度下，原版 basic 请求定位到 UNet 首层 Conv2d 构造忽略 FP16，使首个卷积从 FP16 输入、FP32 权重得到 FP32，交叉注意力的 Q 因而与 K/V 异型。回移已集成的构造 dtype 处理后，真实 SD1.5 权重经加载和迁移保留 FP16，独立卷积相对原生最大绝对差 0.001953125，CUDA 回退 0 次。三客户端默认精度复验作业 196712。 [类型复现及修复证据](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057486479) 构造类型与元组缩放补丁组合后，三个原版客户端均在 RTX 4090 按默认 FP16 UNet 和 BF16 VAE 完成 20 步，生成 512×512 PNG，无缓存节点和 CUDA 回退。同提示词对原生图像 PSNR 10.52 dB，共享原生初始噪声的独立对照为 46.97 dB，集成框架的原版默认输入为 46.98 dB。作业 196755、196802、194978。 [默认精度](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057796548) [初始噪声对照](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057821794) 作业 194978 的包与基于 10ba0dd8 加入 #18221 的 9a7a8849f 和 #18222 的 68f2ba91e 后的 1,501 个实现及构建文件一致，两个补丁的摘要匹配。 [评审提交核对](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7083960285) 基于 Jittor 主线 adf3cd45e 移植 channels-last 3D 和 Embedding 初始化钩子后，本原版客户端在 RTX 4090 上用完整 SD1.5 权重和默认 FP16 UNet、BF16 VAE 完成 20 步去噪，返回 512×512 PNG。缓存节点和 CUDA 回退均为 0。同种子原生对照 PSNR 为 46.21 dB。作业 199558。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 1 张 Ascend 910B3 上，未经修改的固定 ComfyUI 源码搭配本地 Jittor 候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 和校验过哈希的官方 SD 1.5 权重，以零回退完成 20 步生成。修复使 Embedding 构造过程调用子类 reset_parameters，原生 PyTorch 对照也通过。固定 Jittor 版本启用严格回退策略启动同一服务时，因缺少 torch.backends.cudnn.is_available 在启动阶段退出，尚未接收客户端请求。启用上游附带的 SaveImageWebsocket 节点，客户端另用不同种子运行一次，实际接收并校验了 512×512 PNG。 |
