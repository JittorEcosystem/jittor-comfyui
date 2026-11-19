# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测在前，上游示例按任务顺序列出。点击设备状态查看验证范围、运行记录或阻塞原因。

[验证记录](validation.md) · [验收与复现方法](testing.md)

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [未验证](validation.md#unit-tests) | [已验证](validation.md#unit-tests)<br>8 个选定测试节点 |
| [基础 HTTP API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py) | [阻塞](validation.md#basic-api-example) | [已验证](validation.md#basic-api-example)<br>1 条运行记录 | [不适用](validation.md#basic-api-example) | [阻塞](validation.md#basic-api-example) |
| [WebSocket API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py) | [阻塞](validation.md#websockets-api-example) | [已验证](validation.md#websockets-api-example)<br>1 条运行记录 | [不适用](validation.md#websockets-api-example) | [阻塞](validation.md#websockets-api-example) |
| [WebSocket 图像流](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py) | [阻塞](validation.md#websockets-api-example-ws-images) | [已验证](validation.md#websockets-api-example-ws-images)<br>1 条运行记录 | [不适用](validation.md#websockets-api-example-ws-images) | [阻塞](validation.md#websockets-api-example-ws-images) |
