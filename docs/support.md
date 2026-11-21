# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

先列出上游单测，再列出官方任务。有通过记录的任务排在前面，其次是部分验证的任务。任务名链接到固定提交的上游示例，设备状态链接到验证记录。

当前集成固定使用 [comfy master](https://github.com/Comfy-Org/ComfyUI/tree/0263e48806e5be43fa926d3961caac29cd268d84) 和 [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d)。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 项目 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [上游单测](testing.md) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [通过](validation.md#unit-tests)<br>8 个选定测试节点 |
| [基础 HTTP API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py) | [阻塞](validation.md#basic-api-example) | [通过](validation.md#basic-api-example)<br>选定测试记录 | [不适用](validation.md#basic-api-example) | [阻塞](validation.md#basic-api-example) |
| [WebSocket API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py) | [阻塞](validation.md#websockets-api-example) | [通过](validation.md#websockets-api-example)<br>选定测试记录 | [不适用](validation.md#websockets-api-example) | [阻塞](validation.md#websockets-api-example) |
| [WebSocket 图像流](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py) | [阻塞](validation.md#websockets-api-example-ws-images) | [通过](validation.md#websockets-api-example-ws-images)<br>选定测试记录 | [不适用](validation.md#websockets-api-example-ws-images) | [阻塞](validation.md#websockets-api-example-ws-images) |

通过指记录中的选定范围已通过。部分验证表示只覆盖了部分范围。阻塞表示当前条件下无法完成验收。未验证表示尚无验收结论。不适用表示该项不在此设备的验收范围内。
