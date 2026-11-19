# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Verified |

**Official suites / Ascend**

- `smoke`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `0263e48806e5`

<a id="basic-api-example"></a>

## Basic HTTP API

Upstream example: [`script_examples/basic_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Unverified | The client examples completed against an SD1.5 server using native PyTorch 2.15.0+cu132. CUDA validation is pending a rerun against a server with the Jittor compatibility frontend active. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |

<a id="websockets-api-example"></a>

## WebSocket API

Upstream example: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Unverified | The client examples completed against an SD1.5 server using native PyTorch 2.15.0+cu132. CUDA validation is pending a rerun against a server with the Jittor compatibility frontend active. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |

<a id="websockets-api-example-ws-images"></a>

## WebSocket image stream

Upstream example: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Unverified | The client examples completed against an SD1.5 server using native PyTorch 2.15.0+cu132. CUDA validation is pending a rerun against a server with the Jittor compatibility frontend active. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
