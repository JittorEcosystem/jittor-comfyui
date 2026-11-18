# Upstream guide

Upstream: https://github.com/Comfy-Org/ComfyUI @ `0263e48806e5be43fa926d3961caac29cd268d84` (master).

- The official tests live in the upstream checkout (`tests/` or `test/`); run them the
  upstream way;
- No upstream snapshot is vendored here: `upstream/lock.json` fixes the source and
  `support/upstream-suites.json` records runnable selections; see `upstream/README.md`
  for why;
- Failures are recorded as upstream defects here, never worked around.
