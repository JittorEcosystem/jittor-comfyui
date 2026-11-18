# Quickstart

1. Install Jittor `2.0.2` (`46ab3ae961c96ff63f0cc9b0f58155f58bdaafc1`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Check out upstream `https://github.com/Comfy-Org/ComfyUI` at the pinned commit `0263e48806e5be43fa926d3961caac29cd268d84`;
3. Confirm the integration with `python examples/minimal.py`, then run the official
   examples inside that checkout as their own documentation says (task list and entry
   points on the [support page](support.en.md));
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: Puts the compat layer inside a real large application: node-graph execution, model management and memory policy.

This checkout has not been validated on a device; commands follow the upstream
documentation.
