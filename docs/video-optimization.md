# 网页视频优化

面向服务器 3 Mbps 总出口，在本机从 `素材/视频文件/` 生成网页版本，原始素材保持不变。服务器拉取 GitHub 后只需正常构建 Vue，无需安装 FFmpeg。

## 当前结果

- 共 89 个视频：217,505,372 字节 → 80,677,171 字节，减少 62.9%。
- 第 15 例动画：10,491,116 → 721,110 字节；完整操作：13,818,168 → 1,489,681 字节。
- 保留原分辨率、时间轴、已有音轨；操作录屏仍为 1800 × 1120，动画仍为 1280 × 720。
- 重新编码采用 H.264、CRF 26、VBV maxrate/bufsize 900k，约每两秒一个关键帧；该 VBV 参数不表示每一瞬间或整个 MP4 的码率严格小于 900 kbps。
- 若重新编码反而更大，则保留原编码；已有的低码率车辆视频仅无损重新封装。
- 所有 MP4 将 `moov` 索引置于媒体数据之前（faststart），避免起播时先读取文件尾部。
- 每个文件的来源、大小、时长、平均码率和原始/网页 SHA-256 记录在 `tools/video-manifest.json`。

## 播放行为

保留封面，点击播放后才创建播放器并请求视频；播放器使用 `preload="none"`。关闭弹窗、切换案例/播放模式或离开组件时，暂停旧视频、清除 `src` 并执行 `load()`，释放下载资源。打开案例弹窗时卸载实例播放器；标签页切到后台后暂停播放。

## 重新生成

在本机安装 FFmpeg 并加入 PATH，或安装仅供本机使用的工具包：

```powershell
.\.venv\Scripts\python.exe -m pip install imageio-ffmpeg
.\.venv\Scripts\python.exe tools/optimize_videos.py
```

脚本始终从原始素材生成，不对已经压缩过的网页版本进行二次压缩。也可以用 `FFMPEG_BINARY` 环境变量指定 FFmpeg 可执行文件。输出覆盖 `frontend/public/media/` 中对应 MP4，并更新 manifest。

`tools/prepare_cases.py` 会将原始案例视频复制到网页目录；若运行了它，必须随后运行 `tools/optimize_videos.py`，再进行前端构建。

## 验证与部署

```powershell
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py check
Set-Location frontend
pnpm build
Set-Location ..
```

在 Django 本地 API 已运行时，启动 `pnpm dev`（或 `pnpm preview --port 4183`），运行：

```powershell
node tools/visual_qa.cjs http://127.0.0.1:5173 artifacts/video-optimization
node tools/cases_qa.cjs http://127.0.0.1:5173 artifacts/video-optimization
node tools/video_network_qa.cjs http://127.0.0.1:4183
```

本次已通过首页/招聘页视觉检查、案例页四种宽度布局检查、全部 82 个实例视频及 6 个案例弹窗播放检查。生产构建在浏览器模拟 3 Mbps、80 ms 延迟、禁用缓存的情况下，第 15 例动画约 0.91 秒开始播放，起播后无卡顿；首页和案例页点击前视频请求数为 0，Range 请求返回 206，关闭及切换播放器已清除旧资源。检查结果和截图保存在本机 `artifacts/video-optimization/`。

提交本次视频、播放器代码和工具后，服务器按现有流程拉取 GitHub 并运行 `pnpm build` 即可应用；此次无需调整 Nginx 配置。部署后需检查真实视频 URL 的 Range 请求是否返回 `206 Partial Content`。浏览器限速测试只模拟单个访客，实际访问仍受服务器总带宽、并发人数和网络质量影响。
