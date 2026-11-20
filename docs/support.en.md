# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Upstream unit tests come first, followed by official tasks. Tasks with a passing record appear first, followed by partially verified tasks. Task names link to examples at the pinned upstream commit. Device statuses link to validation details.

This integration pins [comfy master](https://github.com/Comfy-Org/ComfyUI/tree/0263e48806e5be43fa926d3961caac29cd268d84) and [Jittor 2.0.2](https://github.com/uyzhang/jittor/tree/f0e8625527aa39b62280ba936ada1c791ac2158d).

[Validation](validation.en.md) · [Acceptance and reproduction](testing.en.md)

| Item | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Upstream unit tests](testing.en.md) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Unverified](validation.en.md#unit-tests) | [Passed](validation.en.md#unit-tests)<br>8 selected test nodes |
| [Basic HTTP API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py) | [Blocked](validation.en.md#basic-api-example) | [Passed](validation.en.md#basic-api-example)<br>Selected test run | [Not applicable](validation.en.md#basic-api-example) | [Blocked](validation.en.md#basic-api-example) |
| [WebSocket API](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py) | [Blocked](validation.en.md#websockets-api-example) | [Passed](validation.en.md#websockets-api-example)<br>Selected test run | [Not applicable](validation.en.md#websockets-api-example) | [Blocked](validation.en.md#websockets-api-example) |
| [WebSocket image stream](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py) | [Blocked](validation.en.md#websockets-api-example-ws-images) | [Passed](validation.en.md#websockets-api-example-ws-images)<br>Selected test run | [Not applicable](validation.en.md#websockets-api-example-ws-images) | [Blocked](validation.en.md#websockets-api-example-ws-images) |

Passed applies to the recorded scope. Partially verified indicates incomplete coverage. Blocked means validation could not finish under the current conditions. Unverified means no validation conclusion is recorded. Not applicable means the item is outside the validation scope for that device.
