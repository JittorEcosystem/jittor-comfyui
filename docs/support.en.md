# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests come first, followed by upstream examples. Select a device status to see the scope, run evidence or reason for a blocker.

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.en.md) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Verified](validation.en.md#unit-tests)<br>8 selected test nodes |
| [Basic HTTP API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py) | [Blocked](validation.en.md#basic-api-example) | [Verified](validation.en.md#basic-api-example)<br>1 recorded run | [Not applicable](validation.en.md#basic-api-example) | [Blocked](validation.en.md#basic-api-example) |
| [WebSocket API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py) | [Blocked](validation.en.md#websockets-api-example) | [Verified](validation.en.md#websockets-api-example)<br>1 recorded run | [Not applicable](validation.en.md#websockets-api-example) | [Blocked](validation.en.md#websockets-api-example) |
| [WebSocket image stream](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py) | [Blocked](validation.en.md#websockets-api-example-ws-images) | [Verified](validation.en.md#websockets-api-example-ws-images)<br>1 recorded run | [Not applicable](validation.en.md#websockets-api-example-ws-images) | [Blocked](validation.en.md#websockets-api-example-ws-images) |
