---
name: yomi-hyperframes
description: 用于 Yomi 的口播教程剪辑。把实拍、录屏、可编辑图文与 Blender 镜头放在同一条 HyperFrames 时间线上，按台词调剪点和音效，交付工程及试剪。
---

从用户指定项目或资料包定位 HyperFrames/index.html，先读实际时间线和素材。沿用用户已改的剪点。使用 Node.js 22+、FFmpeg、项目 package.json 固定的 HyperFrames 版本。进入 HyperFrames 目录执行 npm run dev 可打开预览。若已有预览先复用。不要双击 HTML 代替预览。

## 先剪口播
- 有逐字稿与带时间码字幕时，对照原声选取最后一次说完整且语义正确的版本。去掉重录口令和未完句。稿外实测结果、限定条件和临时修正保留待核。只有练习素材时，先演示现成时间线，勿模拟真人录制。
- 输出一份剪辑单，包含原片入点、出点、成片位置、保留原因及缺录列表。先试剪含本人、操作和动画的一小段，保留原视频和原声。
- 对齐录屏时从鼠标移近前留到结果可辨认，压缩过长等待。真人画面开始缩小时同步露出动画，数字停稳后给观众阅读时间。为补录列出缺失镜头，不编造产品界面。

## 修改工程
- 练习时间线按秒计。8 秒 links 的文字和模型名可通过变量修改。compositions/links.html 中三个 beat 是局部时间。要改单次音效落点，先在 Sources/links/sound.py 中改相应起音，重新生成并替换 assets/links.wav，避免移动整个混音。30 秒 swarm 修改数据时同步重算条形和重叠，94 秒 cost 改价格时同步改用量及范围。
- 45 秒 arrival 为十秒无声进站画面，声音来自独立 sfx-arrival。更换 A 版请一起换成 arrival-A.wav。55 秒 boarding 固定。局部替换时只改目标标签的 src，保留后续镜头时间。素材路径相对工程。要改列车位置或相机，回到 Blender 源工程。
- 每个视频、声音和组合要有稳定 id、data-start、data-duration、data-track-index。素材按来源时间用 data-media-start 裁切，注意音频只用一份。新动画使用可定位的暂停时间线，正确注册 window.__timelines。不要用整片扁平视频覆盖原有图层。

## 验收
运行 npm run check，再用 npm run dev 拖动时间线检查切点前后、字幕、标识和音效。报告工具实际报错。先按用户需要导出改过的范围，交付预览和源文件。只在用户明确要求时上传。
