# From a downloaded kit to a checked movie / 从解压到交片

Use Blender **5.3.0**, Python 3.11 or 3.12 for post, and FFmpeg plus ffprobe with H.264 and AAC. The .blend files open without a Python install. Run commands from the extracted folder. Replace `blender` with its absolute executable path if needed. Keep outputs separate from the kit. On Windows use `& "…\blender.exe"` for a quoted executable.

只看模型时直接打开 Blender 文件。命令行按包根目录执行，建议在独立 Python 环境安装后期依赖。请给每次改版使用单独的输出目录，笔记本和脚本不会替你购买算力。

## 1 · Verify before editing

For the source checkout and five-piece study alone, run `python tools/verify.py --source-only`. The commands below require both large production files in `models/`. 仅校验仓库和五件模型时，添加 `--source-only`。整场测试需另备两个制作版工程。

```sh
python tools/verify.py
python -m pip install -r requirements.txt
blender -b --factory-startup --disable-autoexec --python-exit-code 13 -P tools/smoke.py
```

Verify the ZIP hash separately before running code. The bundled digest list checks accidental corruption. The Blender test opens both files, compares the inventory and image bytes, checks eight timeline samples and appends all marked collections into a blank scene. Floating-point differences across platforms are reported for review. Re-verify the original copy when diagnosing a modified project.

## 2 · Reuse a group

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 13 -P tools/extract.py -- ../sheep-lamp.blend "Sheep 01" "Oil lamp 01"
```

Choose a fresh output name. Quotes matter. Use names marked `piece` in [the index](../catalog/collections.csv). The tool appends editable local data, creates instances on a line 2.5 m apart and preserves their animation. Use the instance handle to place a prop. Large pieces may overlap, so export them separately. A group such as `B - Masonry` keeps the spatial relationship of many walls. Its pivot and dimensions cover the entire group. The 38 sheep share a field transform. Move the instance instead of editing that shared parent. Inside Blender, use File → Append → The-Watch.blend → Collection. Enable Instance Collections to respect placement offsets, or use the Asset Browser. Appending loose objects keeps their original world coordinates. The pasture is hundreds of metres from the lane.

新建单件文件请使用上面的命令。移动名称带 move me 的空物体。需要修改子网格时，可通过 Outliner 的 Blender File 视图找到本地集合，或直接另存整场工程后编辑源集合。牧场变换供多只羊共用，切勿单独删除。整场按原机位布置，附近住宅、远山和遮挡物可能跨区服务，不宜按区域直接隐藏后出成片。

## 3 · Six-frame local proof

```sh
python tools/batch.py ../pilot --blender blender
python tools/guide.py ../guide.wav
python tools/finish.py ../pilot ../silent-check.mp4 --keys
```

`batch.py` renders 1, 236, 865, 1105, 1660 and 1728 at 640×360 and 4 samples. Automatic backend selection tries OptiX, CUDA, then CPU. Set `WATCH_GPU=CPU` for a CPU check. Use `--require-gpu` for an NVIDIA worker, with `WATCH_GPU=CUDA` if needed. A frame seen in Blender lacks the procedural sky, display grade, lens spill and end card applied by the scripts. The supplied sky is specific to this shot. Revisit `grade.py` if the camera, horizon or timing changes.

`--keys` holds each image until the next sample, producing a duration check, with silent audio unless WATCH_AUDIO is set. It cannot show camera motion or contact. For a continuous motion pass on an editing copy, simplify heavy scatter, use Workbench at 960×540, 24 fps, render to a fresh numbered sequence and review in real time with temporary sound. Test movement, then return to full geometry for light and focus checks.

## 4 · Audio and end card

```powershell
$env:WATCH_AUDIO = (Resolve-Path ../guide.wav).Path
python tools/finish.py ../pilot ../timing.mp4 --keys
python tools/check_delivery.py ../timing.mp4 --size 640x360 --fps 24 --frames 1920
```

On Linux export `WATCH_AUDIO=/path/to/guide.wav`. Replace it for delivery with your own licensed 80 s mix. Use the [cue sheet](../templates/cues.csv). The guide is a metronomic sketch. Do not release it by accident. Without audio the silent file is expected to fail the sound check. `WATCH_CARD` can point to your own 16∶9 white-on-black mask. Without it, Pillow draws Luke 2:14 using its bundled default font. The last 48 moving frames gradually soften. The last image then holds through frame 1920 while the text settles. Update title, sound cues and captions together after retiming.

## 5 · Full output on an authorized GPU

```sh
python tools/batch.py ../production --blender blender --require-gpu --full --start 1 --end 48
```

First inspect a colour proof at production settings. For instance use `--start 1660 --end 1660` with `--full`. For the full range change the end to 1728. Rerun in the same folder to process the next missing frames. A call attempts one chunk of 48 by default. `--max-chunks` changes this limit. `--minutes` is a soft check between chunks, never a billing cap. Keep one writer per output folder. [Colab.ipynb](../Colab.ipynb) is an optional handoff with RUN and FULL disabled. Check the remote archive, storage and driver before renting. Stop the runtime manually. No remote run has been tested for this release.

分批渲染先测开场、巷道、门口和最亮处。用实测最慢帧和冷启动估价，预计用量超过剩余额度就停。Drive 空间须另查。先查已有任务，断线后验收现有文件，再继续同一版本。不能在同一目录混合不同采样、脚本或设备后端。重做调色时用另一目录复制合格原始帧和摄影机 JSON，再运行新版调色。

The production path uses 1920×1080 at 48 Cycles samples. `render.py` writes transparent RGBA plus camera JSON. Frames 1–864 use 8-bit PNG, the lane and shelter use 16-bit PNG. `grade.py` outputs numbered JPEGs. Keep all three per frame and `settings.json`. A stale, truncated or mismatched output should be isolated in a separate working directory. Never clear source assets to fix a cache error. The settings check tracks the scene, renderer, grade, backend, Blender version, width and samples. Independently record driver, Python package versions and hardware.

## 6 · Finish and inspect

```sh
python tools/finish.py ../production ../watch.mp4
python tools/check_delivery.py ../watch.mp4 --size 1920x1080 --fps 24 --frames 1920
```

Supply WATCH_AUDIO before finishing. For captions add `--srt ../watch.en.srt` to the check. The checker inspects decode, duration, track alignment, sample peak and optional SRT ordering. Watch once silently, once on headphones, once on a phone. Inspect 864/865, infant cue, threshold, first readable text and final frame. Listen for clipped transients and check subtitle meaning manually. Archive the source, rights ledger, versions, frame exceptions, mix and checksums with a rollback copy.
