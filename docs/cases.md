# 演示案例页维护

`/cases/` 沿用 `App.vue` 的路径判断，与 `/careers/` 使用相同方式，不引入 Vue Router。页头、移动菜单、咨询弹窗与完整页脚复用现有组件。站内导航返回首页对应区块，“案例演示”在独立页高亮。

## 内容与媒体

- 车辆与特种工况共六段，道路与场景仿真两段，结构与接触仿真一段；信息集中在 `frontend/src/config/demoCases.js`。原有三段封面沿用 `frontend/src/assets/cases/`，视频沿用 `frontend/public/media/`。
- 新增六段原始素材保留于 `素材/视频文件/新建文件夹/`；网页 MP4 和真实关键帧 JPEG 放在 `frontend/public/media/cases/`。运行 `.venv/Scripts/python tools/prepare_additional_cases.py` 可重新生成六段网页副本、960px 封面及优化清单。视频保留原生尺寸，使用现有压缩与 faststart 流程；卡片时长按当前视频实际时长显示。
- 新分区与车辆、EchoAgent 分区复用相同卡片和 `CaseVideoDialog.vue`；五项区块导航在窄屏横向滚动。只有点击卡片才创建播放器；41 个实例仍指原有多体动力学实例库。
- 三段 EchoAgent 原始录屏保留于 `素材/视频文件/agent/`；网页副本与从视频抽取的 960px JPEG 封面放在 `frontend/public/media/agent/`。
- FreeCAD 原始内容保留于 `素材/视频文件/EchoMBDS-View-42/`。以 `index.html`、`summary.csv` 及逐例目录为来源，保留原编号、中文名和工程名；网页数据在 `frontend/src/config/cases.json`。
- 每例仅把自己的 `poster.jpg`、`session.mp4` 和 `motion.mp4` 复制到 `frontend/public/media/mbds/01/` 至 `41/`。网页不使用合集文件。Vite 构建自动复制 public 媒体到 dist，Nginx 从同一站点根目录提供视频，并支持范围请求。
- 分类采用主要对象：悬架、减振器、发动机与挖掘机归“车辆与悬架”；机械臂、夹爪与仿生手归“机器人”；摆、接触、柔性体与基础关节等归“基础运动”；其他连杆、凸轮、齿轮等归“机构与传动”。41 例均分入一个类别。

默认选择 13 双横臂悬架，首屏和播放器先显示真实封面，目录图片懒加载。选例时更新封面、标题、工程名与目录状态，点击播放或模式按钮后才创建视频元素；切换时停止旧视频。上一例/下一例按原编号循环；若新实例不在当前搜索或分类中，清除筛选以显示选中项。视频弹窗沿用原生 dialog 交互，支持关闭按钮、点击遮罩和 Escape，关闭时暂停并将焦点还给触发卡片。

已移除弹跳砖块及其对应素材，后续实例编号连续前移；双横臂悬架现为 13。操作录屏和运动回放不表述为物理精度验证。

重新生成网页副本与元数据：

```powershell
python tools/prepare_cases.py
# 先启动 Vite，再从真实视频重新抽取封面：
node tools/extract_agent_posters.cjs
```

原始素材已按仓库约定保留在素材目录；网页运行无须访问该目录，也不使用本机绝对路径。部署继续使用现有 `deploy/windows/nginx.conf` 的 `try_files $uri $uri/ /index.html`，支持 `/cases/` 直接访问与刷新；无需修改 Waitress 或 Django API。

`素材/视频文件/EchoMBDS-View-42/All-41.mp4` 是超过 GitHub 单文件大小限制的原始合集，仅在本机留档，不纳入 Git 仓库；仓库包含 41 个逐例原始视频与网页所需副本。

## 验收命令

先启动 Django 8000 和 Vite 5173：

```powershell
pnpm --dir frontend build
.venv/Scripts/python manage.py test
.venv/Scripts/python manage.py check
node tools/visual_qa.cjs
node tools/cases_qa.cjs
```

生产构建可使用 `pnpm --dir frontend preview --port 4173`，然后运行 `node tools/cases_qa.cjs http://127.0.0.1:4173 artifacts/production`。预览使用现有 Vite API 代理连接本地 Django。

案例验收覆盖 1440、1024、390、320px；十二张卡片的实际播放、暂停与焦点恢复及五项区块导航；41 例素材一致性和全部 82 个实例 MP4 的解码播放；初始不加载视频；按编号、中文名和工程名搜索、分类、模式、速度、上下例及连续编号；独立页直接访问、刷新、首页入口和移动菜单。截图在 `artifacts/echosim-cases-desktop.png`、`artifacts/echosim-cases-mobile.png`，生产预览截图在 `artifacts/production/`。
