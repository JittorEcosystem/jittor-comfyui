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
| NVIDIA / CUDA | Blocked | The locked framework stopped at the cuDNN availability query. An isolated candidate based on that lock reached SD1.5 denoising with the stock HTTP workflow after adding the required startup and model-loading interfaces. The first cross-attention call failed on a query, key, and value dtype mismatch. Job 196076. [Validation record](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051450633) On Jittor 10ba0dd8 with #18221 and #18222, the stock ComfyUI server and this official client ran on one RTX 4090 with the full SD1.5 checkpoint. With caching disabled, the workflow completed 20 denoising steps and returned a 512×512 PNG with zero backend fallback attempts. Slurm job 194978. A candidate based on the framework lock completed all three unmodified clients in the stock FP32 mode and returned 512×512 PNGs with zero Jittor CUDA fallbacks. PSNR against native PyTorch was 10.52 dB. A diagnostic replay using identical initial noise from native PyTorch reached 57.50 dB. Jobs 196085, 196093, and 196104. [Stock FP32 results](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051713995) [Controlled-noise comparison](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051854935) The integrated candidate completed all three clients with the stock seed path and the official FP32 option, reaching 53.57 dB PSNR and zero CUDA fallbacks. Job 196105. [Integrated FP32 results](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051914586) The default-precision basic request traced the mismatch to the first UNet Conv2d ignoring FP16 at construction. The convolution received FP16 input and FP32 weights, produced FP32, and then supplied an FP32 query with FP16 key/value to cross-attention. The existing constructor dtype fix port preserved the actual SD1.5 weights as FP16 through loading and migration. Its standalone convolution had a 0.001953125 maximum absolute error versus native Torch and zero CUDA fallbacks. The three-client default-precision replay is job 196712. [Dtype reproduction and evidence](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057486479) With both constructor dtype and tuple-resize patches, all three unmodified clients completed 20 steps on RTX 4090 at the default FP16 UNet and BF16 VAE precision, returned 512×512 PNGs, and recorded no cached nodes or CUDA fallbacks. Compared to the native images, default-seed PSNR was 10.52 dB. A separate shared native initial-noise comparison reached 46.97 dB and integrated Jittor with its unmodified default input reached 46.98 dB. Jobs 196755, 196802, and 194978. [Default precision](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057796548) [Initial-noise comparison](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057821794) The package used in job 194978 matches the 1,501 implementation and build files of 10ba0dd8 with the #18221 head 9a7a8849f and #18222 head 68f2ba91e applied. [Review revision check](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7083960285) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |

<a id="websockets-api-example"></a>

## WebSocket API

Upstream example: [`script_examples/websockets_api_example.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Blocked | The locked framework stopped at the cuDNN availability query. An isolated candidate based on that lock reached SD1.5 denoising with the stock HTTP workflow after adding the required startup and model-loading interfaces. The first cross-attention call failed on a query, key, and value dtype mismatch. Job 196076. [Validation record](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051450633) On Jittor 10ba0dd8 with #18221 and #18222, the stock ComfyUI server and this official client ran on one RTX 4090 with the full SD1.5 checkpoint. With caching disabled, the workflow completed 20 denoising steps and returned a 512×512 PNG with zero backend fallback attempts. Slurm job 194978. A candidate based on the framework lock completed all three unmodified clients in the stock FP32 mode and returned 512×512 PNGs with zero Jittor CUDA fallbacks. PSNR against native PyTorch was 10.52 dB. A diagnostic replay using identical initial noise from native PyTorch reached 57.50 dB. Jobs 196085, 196093, and 196104. [Stock FP32 results](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051713995) [Controlled-noise comparison](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051854935) The integrated candidate completed all three clients with the stock seed path and the official FP32 option, reaching 53.57 dB PSNR and zero CUDA fallbacks. Job 196105. [Integrated FP32 results](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051914586) The default-precision basic request traced the mismatch to the first UNet Conv2d ignoring FP16 at construction. The convolution received FP16 input and FP32 weights, produced FP32, and then supplied an FP32 query with FP16 key/value to cross-attention. The existing constructor dtype fix port preserved the actual SD1.5 weights as FP16 through loading and migration. Its standalone convolution had a 0.001953125 maximum absolute error versus native Torch and zero CUDA fallbacks. The three-client default-precision replay is job 196712. [Dtype reproduction and evidence](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057486479) With both constructor dtype and tuple-resize patches, all three unmodified clients completed 20 steps on RTX 4090 at the default FP16 UNet and BF16 VAE precision, returned 512×512 PNGs, and recorded no cached nodes or CUDA fallbacks. Compared to the native images, default-seed PSNR was 10.52 dB. A separate shared native initial-noise comparison reached 46.97 dB and integrated Jittor with its unmodified default input reached 46.98 dB. Jobs 196755, 196802, and 194978. [Default precision](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057796548) [Initial-noise comparison](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057821794) The package used in job 194978 matches the 1,501 implementation and build files of 10ba0dd8 with the #18221 head 9a7a8849f and #18222 head 68f2ba91e applied. [Review revision check](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7083960285) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |

<a id="websockets-api-example-ws-images"></a>

## WebSocket image stream

Upstream example: [`script_examples/websockets_api_example_ws_images.py`](https://github.com/Comfy-Org/ComfyUI/blob/0263e48806e5be43fa926d3961caac29cd268d84/script_examples/websockets_api_example_ws_images.py)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
| NVIDIA / CUDA | Blocked | The locked framework stopped at the cuDNN availability query. An isolated candidate based on that lock reached SD1.5 denoising with the stock HTTP workflow after adding the required startup and model-loading interfaces. The first cross-attention call failed on a query, key, and value dtype mismatch. Job 196076. [Validation record](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051450633) On Jittor 10ba0dd8 with #18221 and #18222, the stock ComfyUI server and this official client ran on one RTX 4090 with the full SD1.5 checkpoint. With caching disabled, the workflow completed 20 denoising steps and returned a 512×512 PNG with zero backend fallback attempts. Slurm job 194978. A candidate based on the framework lock completed all three unmodified clients in the stock FP32 mode and returned 512×512 PNGs with zero Jittor CUDA fallbacks. PSNR against native PyTorch was 10.52 dB. A diagnostic replay using identical initial noise from native PyTorch reached 57.50 dB. Jobs 196085, 196093, and 196104. [Stock FP32 results](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051713995) [Controlled-noise comparison](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051854935) The integrated candidate completed all three clients with the stock seed path and the official FP32 option, reaching 53.57 dB PSNR and zero CUDA fallbacks. Job 196105. [Integrated FP32 results](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7051914586) The default-precision basic request traced the mismatch to the first UNet Conv2d ignoring FP16 at construction. The convolution received FP16 input and FP32 weights, produced FP32, and then supplied an FP32 query with FP16 key/value to cross-attention. The existing constructor dtype fix port preserved the actual SD1.5 weights as FP16 through loading and migration. Its standalone convolution had a 0.001953125 maximum absolute error versus native Torch and zero CUDA fallbacks. The three-client default-precision replay is job 196712. [Dtype reproduction and evidence](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057486479) With both constructor dtype and tuple-resize patches, all three unmodified clients completed 20 steps on RTX 4090 at the default FP16 UNet and BF16 VAE precision, returned 512×512 PNGs, and recorded no cached nodes or CUDA fallbacks. Compared to the native images, default-seed PSNR was 10.52 dB. A separate shared native initial-noise comparison reached 46.97 dB and integrated Jittor with its unmodified default input reached 46.98 dB. Jobs 196755, 196802, and 194978. [Default precision](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057796548) [Initial-noise comparison](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7057821794) The package used in job 194978 matches the 1,501 implementation and build files of 10ba0dd8 with the #18221 head 9a7a8849f and #18222 head 68f2ba91e applied. [Review revision check](https://github.com/JittorEcosystem/jittor-comfyui/pull/17#issuecomment-7083960285) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official execution_test suite passes 8/8 on Ascend; the example tasks still need a running ComfyUI server and model files |
