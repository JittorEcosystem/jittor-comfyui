# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Passed |

**Official suites / Ascend**

- `smoke`: 8 collected, 8 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `0263e48806e5`

<a id="basic-api-example"></a>

## Basic HTTP API

Upstream example: [`script_examples/basic_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/basic_api_example.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Passed | official suite script_examples/basic_api_example.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passed 8/8 on Ascend. This script requests v1-5-pruned-emaonly.safetensors. The existing local service reports a CPU device and an empty CheckpointLoaderSimple model list. The example still requires an Ascend service with the specified model. |

See `basic-api-example:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="websockets-api-example"></a>

## WebSocket API

Upstream example: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Passed | official suite script_examples/websockets_api_example.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passed 8/8 on Ascend. This script requests v1-5-pruned-emaonly.safetensors. The existing local service reports a CPU device and an empty CheckpointLoaderSimple model list. The example still requires an Ascend service with the specified model. |

See `websockets-api-example:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="websockets-api-example-ws-images"></a>

## WebSocket image stream

Upstream example: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Passed | official suite script_examples/websockets_api_example_ws_images.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passed 8/8 on Ascend. This script requests v1-5-pruned-emaonly.safetensors. The existing local service reports a CPU device and an empty CheckpointLoaderSimple model list. The example still requires an Ascend service with the specified model. |

See `websockets-api-example-ws-images:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).
