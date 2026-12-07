---
title: "Interactive demo: the slope of a line"
date: 2026-12-07
summary: "a marimo notebook embedded in a post: drag the slider to change m in y = mx + b"
tags: [demos, marimo]
---

Drag the slider to change the slope `m` in `y = mx + b` (here `b = 1`).
The notebook runs entirely in your browser, so the first load takes a few seconds.

{{< marimo "line-slider" >}}

The source is [`notebooks/line-slider.py`](https://github.com/aalok-sathe/blog/blob/main/notebooks/line-slider.py).
To re-export after editing it:

```
marimo export html-wasm notebooks/line-slider.py -o static/notebooks/line-slider --mode run
```
