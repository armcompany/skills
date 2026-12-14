# Performance gates

Set budgets by platform, feature and representative device class before implementation. Measure frame time/jank, main/JS/UI thread, GPU/CPU, memory, startup, time to interactive, battery/thermal, app/asset size and network. Nominal frame intervals are 16.67 ms (60 Hz), 11.11 ms (90 Hz), 8.33 ms (120 Hz); actual budgets must account for device load and refresh rate. FPS alone does not demonstrate smoothness. Record device, OS, build mode, scenario, tool, raw report and commit. Missing device/runtime means not validated.
