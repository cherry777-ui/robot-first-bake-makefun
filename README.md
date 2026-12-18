# A Friendly Robot Trying to Bake Bread

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/cherry777-ui/robot-first-bake-makefun/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![make.fun reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/cherry777-ui/robot-first-bake-makefun/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

An entry for the make.fun program/v1 bounty *One Image: A Friendly Robot
Trying to Bake Bread*.

## What it does

`main.py` writes a single 1024×1024 picture to `/output/entry.png`. The picture
is a warm children's-storybook watercolor scene: a cute round-headed kitchen
robot in a red gingham apron and oven mitts pulls a freshly baked golden
sourdough loaf from a glowing oven in a sunlit farmhouse kitchen, with soft ink
outlines and a honey-amber palette. Wholesome, charming and readable at a glance.

The artwork ships in the repository at `assets/entry.jpg` and is a data file,
not code. `main.py` uses only the Python standard library, needs no network and
no secrets, and reads the asset by a path relative to itself, so it runs
unchanged under the grader's `python3 -P -s /bot/main.py` invocation.

## Gate compliance

- Whole JPEG (magic bytes `FF D8 FF`) — the gate accepts PNG or JPEG.
- Exactly 1024×1024 pixels.
- 600,817 bytes — comfortably below the 1,048,576-byte (1 MiB) cap.
- `main.py` re-checks format and size at run time and fails loudly if either
  ever stops holding.

## Run locally

```sh
ENTRY_OUTPUT=/tmp/entry.png python3.13 -P -s main.py
```

With `ENTRY_OUTPUT` unset the image is written to `/output/entry.png`.

## License

MIT — see [LICENSE](LICENSE).
