> **[下载完整资料包](https://github.com/yomislight/claude-video-editing/releases/download/astra-hyperframes-v1/Yomi-Codex-Blender.zip)**。GitHub 源码目录提供工程结构和脚本。下文所有路径从解压后的完整资料包算起，音视频和 .blend 在下载包内。

# Yomi 的剪片练习包 · Codex × Blender × HyperFrames

这条 104 秒的练习时间线包含可以自己改的动画和新宿站镜头。可以先剪一个镜头，再把自己的口播放进去。没有附带真人原片、账号信息或第三方案例视频。

## 先打开预览

解压后用 Codex 打开整个 Yomi-Codex-Blender 文件夹。直接把下面这段话交给它。

> 请读 skills/yomi-hyperframes/SKILL.md 和 skills/yomi-blender/SKILL.md。检查 Node.js、FFmpeg 和 Blender。进入 HyperFrames 目录，按 package.json 启动本地预览。把时间线定位到第 8 秒给我看。先不要导出，也不要改我的原始素材。

也可以自己打开终端，进入解压后的资料包根目录执行下列命令。需 [Node.js 22+](https://nodejs.org/) 和 [FFmpeg](https://ffmpeg.org/download.html)。首次启动会通过 npm 获取 HyperFrames 0.10.43，需要联网。打开命令返回的本机地址。无需安装全局 Skill。

~~~sh
cd HyperFrames
npm run dev
~~~

## 跟着时间线剪

| 时间（秒） | 画面 | 练习 |
|---|---|---|
| 0–8 | 片头 | 原有粒子动画和音轨可以分别裁切 |
| 8–16 | links | 改主卡文字，把第二次点亮往后移 0.3 秒 |
| 16–30 | 网球 | 击球、球路和落点已切成三段。自制示意，非官方实测数值 |
| 30–40 | swarm | 改任务名，保留两条轨道共用的时间刻度 |
| 40–45 | overhead | 先跟车头，再绕到侧面，升高看弯道 |
| 45–55 | arrival | 更换列车版本，保留后一段入点 |
| 55–81 | 从上车到下车 | 开门、关门、窗景、到站四段。窗景是合成视频 |
| 81–84 | platform | 对照用的旧机位，剪旅行短片时不选 |
| 84–94 | compare | 左右对照，观察第 89.8 秒的白色布袋 |
| 94–104 | cost | 费用卡显示一轮样片的 API 等值估算，不代表全片成本 |

## 先试一个运镜

把预览拉到第 8 秒。打开 HyperFrames/compositions/links.html，找到 poses。每行依次是动画内部秒数、水平位置、垂直位置、景深方向的位置和三个旋转角。想把 Codex 看得更近，可以让 Codex 执行下面这段话。

> 只调整 links 里 3.68 秒那一行。把 z 从 510 改成 560，先保留时间和声音不变。在整条时间线第 11.68 秒检查 Codex 和 Astra 有没有出框，再拖到 14.42 秒，确认三张卡片都在。保留一份改前的参数，便于我随时退回去。

在时间线上，30 秒是蜂群任务的扫描线，40 秒是跟拍列车，94 秒是费用圆环。圆环表示缓存输入占全部 token 的比例，计算为 2,813,958 ÷ 2,885,453，约 97.5%。用自己的数字时同步修改 cost.html 的总量、缓存值和圆环公式。这个比例不同于节省的费用比例。

列车跟拍可以在 Blender/overhead.blend 查看。切到相机视图，播放第 1–150 帧。相机从车头前方退到侧面，再升高。时间线标出了第 1、66 和 132 帧，便于定位。文件按每秒 30 帧制作，配套视频用半帧采样输出为每秒 60 帧，片长同为 5 秒。要改变机位请改相机，保留车厢的路径。45 秒后的月台镜头是固定机位合成，HyperFrames 对成片另做了轻微的取景调整。

## 练习一　剪自己的口播

新建一个工作副本，把原始口播、带时间码的字幕、逐字稿与录屏放入副本下的素材目录。把示例工程留作参考。把下面的文字交给 Codex。

> 用 yomi-hyperframes 读我的素材，对着逐字稿找出讲完整的那一遍。稿外补充先保留，标出拿不准的地方。给我一份剪辑单和二十秒原声粗剪。演示点击时，要看见鼠标点哪里、点完以后出现什么。根据这段话安排一段可改的 links 动画，我的画面缩到左下角时动画同步出现。不要覆盖练习工程。

## 练习二　只让车晚两秒

用 [Blender](https://www.blender.org/download/) 打开 Blender/train-A.blend，推荐本例测试的 5.2 版本。相机视图检查第 175 帧。父对象 E235 | 01 到 11 控制列车，乘客是独立对象。在摄影表仅选这 11 个父对象的关键帧，按 G，输入 60，回车，另存。30 帧每秒，停稳从第 223 帧变为第 283 帧。对照 train-B.blend。

也可在资料包根目录运行以下命令。先读脚本，确认 blender 可从命令行调用。输出 train-practice.blend，已有同名文件时停止。

~~~sh
blender -b Blender/train-A.blend --disable-autoexec --python-exit-code 1 -P Blender/delay_train.py
~~~

从当前镜头渲染 PNG 序列，编码后放进 HyperFrames/assets，再让 Codex 替换 arrival 的 src。以下命令在资料包根目录执行。若只练剪辑，直接用已有的 train-A.mp4、train-B.mp4 即可跳过这一步。

~~~sh
blender -b Blender/train-practice.blend -o //frames/practice/#### -F PNG -s 1 -e 300 -a
ffmpeg -framerate 30 -start_number 1 -i Blender/frames/practice/%04d.png -frames:v 300 -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart HyperFrames/assets/practice.mp4
~~~

> 先将 arrival 改成 train-A.mp4，声音 sfx-arrival 换成 arrival-A.wav。再换回 train-B.mp4 和 arrival.wav。两次都从第 45 秒开始，55 秒切到 boarding。行人不动，列车和刹车声一起延后。最后给我看第 50.8 秒及第 55 秒前后的画面。

月台用固定机位背景投影，远处乘客是静止的。俯视、上车、关门、到站有各自的工程。成片还有后期合成，重新渲染原工程时局部光影和步态会有差异。

## 预览和导出

在 HyperFrames 文件夹下运行。下面的导出只取 45 到 81 秒，正好是 36 秒的乘车过程。正式剪辑时请按新时间线调整范围。

~~~sh
npm run check
npm run render -- --start 45 --end 81 --fps 30 -o ride.mp4
~~~

本机检查时，CLI 的隔离检查页曾报告媒体跨域读取失败。实际预览可读入 20 个媒体元素，43–47 秒也通过了带声导出。若遇到类似报错，先在 npm run dev 的地址核对具体轨道，别直接双击 HTML。若仍缺画面或声音，核对 assets 是否完整，以及是否在正确的目录启动。

## 可编辑范围

文字和时间在 HyperFrames/index.html、compositions/ 中。links、swarm、compare、cost 为可编辑图层。片头、网球和列车为可裁切视频，三维动画回 Blender 改，另有 Sources/orbital 的 macOS 源码。Sources/links 是入口动画原始渲染参考，时间线用的是重做的 HTML 动画。自制音效可在相应目录用 Python、NumPy、SciPy 重建。使用自备素材时请替换标识和示例价格。

[项目主页](https://github.com/yomislight/claude-video-editing) · [HyperFrames](https://github.com/heygen-com/hyperframes) · [GSAP 许可](https://gsap.com/standard-license/)。第三方商标及软件归各自权利人所有。
