<script setup>
import { computed, nextTick, onMounted, ref } from 'vue';
import CaseVideoDialog from './CaseVideoDialog.vue';
import { vehicleCases, scenarioCases, structureCases } from '../config/demoCases';
import instances from '../config/cases.json';
import { releaseVideo, useVideoLifecycle } from '../composables/useVideoLifecycle';

const dialog = ref(null);
const agentCases = [
  { title: '前桥平行轮跳', type: 'EchoMBDS-Car', object: '前桥悬架', target: '展示左前轮外倾角、前束角随轮跳行程变化的曲线与采样值。', slug: 'wheel-travel' },
  { title: '前桥悬架联合调校', type: 'EchoVehicle', object: '双移线工况下的悬架方案', target: '展示刚度、阻尼候选方案与基线的对比；候选方案仍需在其他工况验证。', slug: 'suspension-tuning' },
  { title: '带筋壳体静力分析', type: 'EchoMBS-FEA', object: '带筋壳体', target: '展示线性静力求解、位移和等效应力。使用示例材料和粗网格，尚未验证网格收敛或完成强度验收。', slug: 'shell-statics' },
].map(item => ({ ...item, video: `/media/agent/${item.slug}.mp4`, poster: `/media/agent/${item.slug}.jpg` }));
const sections = [
  { id: 'vehicle-cases', nav: '车辆动力学案例', eyebrow: 'VEHICLE CASES', title: '车辆与特种工况', items: vehicleCases },
  { id: 'scenario-cases', nav: '道路与场景仿真', eyebrow: 'ROAD & SCENARIO', title: '道路与场景仿真', items: scenarioCases },
  { id: 'structure-cases', nav: '结构与接触仿真', eyebrow: 'STRUCTURE & CONTACT', title: '结构与接触仿真', items: structureCases },
  { id: 'agent-cases', nav: 'EchoAgent 工程演示', eyebrow: 'ECHOAGENT WORKFLOWS', title: '从需求输入到结果查看', items: agentCases },
];
const categories = ['全部实例', '车辆与悬架', '机构与传动', '机器人', '基础运动'];
const category = ref('全部实例');
const query = ref('');
const defaultInstance = instances.find(item => item.project === 'CarSuspension');
const selected = ref(defaultInstance);
const mode = ref('session');
const speed = ref('1');
const playing = ref(false);
const player = ref(null);
useVideoLifecycle(player);
const list = ref(null);
const filtered = computed(() => instances.filter(item =>
  (category.value === '全部实例' || item.category === category.value) &&
  `${item.id} ${item.title} ${item.project}`.toLowerCase().includes(query.value.trim().toLowerCase())));
const media = (item, file) => `/media/mbds/${item.id}/${file}`;
const source = computed(() => media(selected.value, `${mode.value}.mp4`));

function revealSelected() {
  const active = list.value?.querySelector('[aria-current="true"]');
  if (active) list.value.scrollTop = active.offsetTop - 8;
}
onMounted(() => nextTick(revealSelected));
function openCase(item, trigger) {
  releaseVideo(player.value);
  playing.value = false;
  dialog.value.open(item, trigger);
}

async function start() {
  playing.value = true;
  await nextTick();
  if (player.value) {
    player.value.playbackRate = Number(speed.value);
    player.value.play().catch(() => undefined);
  }
}
async function choose(item) {
  releaseVideo(player.value);
  selected.value = item;
  playing.value = false;
  await nextTick();
}
async function changeMode(value) {
  releaseVideo(player.value);
  mode.value = value;
  playing.value = false;
  await nextTick();
  await start();
}
async function step(direction) {
  const index = instances.findIndex(item => item.id === selected.value.id);
  await choose(instances[(index + direction + instances.length) % instances.length]);
  if (!filtered.value.includes(selected.value)) {
    category.value = '全部实例';
    query.value = '';
  }
  await nextTick();
  revealSelected();
}
</script>

<template>
  <main class="cases-page">
    <section class="cases-hero">
      <div class="section-inner hero-layout">
        <div class="hero-copy">
          <nav class="breadcrumb" aria-label="面包屑"><a href="/">首页</a><span>/</span><a href="/#demo">案例演示</a><span>/</span><span>更多演示案例</span></nav>
          <span class="eyebrow">MORE SIMULATION CASES</span>
          <h1>看见真实仿真过程</h1>
          <p>浏览车辆动力学、道路与场景仿真、结构与接触分析、EchoAgent 工程任务及 EchoMBDS-View 多体机构实例。每段演示都以实际录屏或运动回放呈现。</p>
          <div class="hero-actions"><a class="primary" href="#vehicle-cases">浏览车辆案例 ↓</a><a href="#instance-library">查看 {{ instances.length }} 个仿真实例 ↗</a></div>
        </div>
        <figure class="hero-preview"><img :src="media(defaultInstance, 'poster.jpg')" alt="EchoMBDS-View 第 13 例双横臂悬架真实封面" fetchpriority="high" /><figcaption>EchoMBDS-View · 双横臂悬架</figcaption><span class="instance-count"><b>{{ instances.length }}</b>仿真实例</span></figure>
      </div>
    </section>
    <nav class="section-nav" aria-label="案例区块导航"><div class="section-inner"><a v-for="section in sections" :key="section.id" :href="`#${section.id}`">{{ section.nav }}</a><a href="#instance-library">EchoMBDS-View 实例库</a></div></nav>

    <section v-for="section in sections" :id="section.id" :key="section.id" class="case-section">
      <div class="section-inner">
        <header class="section-heading"><div><span class="eyebrow">{{ section.eyebrow }}</span><h2>{{ section.title }}</h2></div><small>{{ section.items.length }} 个案例 · 点击卡片，观看完整演示 ↗</small></header>
        <div class="demo-grid">
          <button v-for="item in section.items" :key="item.title" class="case-card" type="button" :aria-label="`播放${item.title}`" @click="openCase(item, $event.currentTarget)">
            <span class="card-preview"><img :src="item.poster" :alt="`${item.title}真实录屏封面`" loading="lazy" /><span class="tag">{{ item.extension ? '扩展案例' : item.type }}</span><span v-if="item.duration" class="duration">{{ item.duration }}</span><span class="play-icon" aria-hidden="true">▶</span></span>
            <span class="card-copy"><strong>{{ item.title }}</strong><span>{{ item.target }}</span><span class="watch">{{ section.id === 'agent-cases' ? '查看操作录屏' : '观看案例' }} →</span></span>
          </button>
        </div>
      </div>
    </section>

    <section id="instance-library" class="instance-library">
      <div class="section-inner">
        <header class="section-heading"><div><span class="eyebrow">ECHOMBDS-VIEW / FREECAD</span><h2>多体动力学实例库</h2></div><small>{{ instances.length }} 例 · 逐例封面与视频</small></header>
        <div class="library-filters"><div class="category-filters" aria-label="实例分类"><button v-for="name in categories" :key="name" :aria-pressed="category === name" @click="category = name">{{ name }}</button></div><input v-model="query" type="search" aria-label="搜索实例名称、编号或工程名" placeholder="⌕　搜索实例名称、编号或工程名" /></div>
        <div class="library-layout">
          <article class="library-player">
            <header class="player-heading" aria-live="polite"><h3>{{ selected.id }}　{{ selected.title }}</h3><span>{{ selected.project }}.viewproj</span></header>
            <video v-if="playing" :key="source" ref="player" class="instance-video" :src="source" :poster="media(selected, 'poster.jpg')" controls playsinline preload="none" @loadedmetadata="player.playbackRate = Number(speed)"></video>
            <button v-else class="instance-poster" :aria-label="`播放${selected.id} ${selected.title}${mode === 'session' ? '完整操作' : '动画'}`" @click="start"><img :src="media(selected, 'poster.jpg')" :alt="`${selected.title}封面`" /><span class="play-icon" aria-hidden="true">▶</span></button>
            <div class="player-controls"><button :aria-pressed="mode === 'session'" @click="changeMode('session')">完整操作</button><button :aria-pressed="mode === 'motion'" @click="changeMode('motion')">只看动画</button><button @click="step(-1)">上一例</button><button @click="step(1)">下一例</button><select v-model="speed" aria-label="播放速度" @change="player && (player.playbackRate = Number(speed))"><option value="0.5">0.5 倍</option><option value="1">原速</option><option value="1.5">1.5 倍</option><option value="2">2 倍</option></select></div>
            <div class="player-description"><strong>FreeCAD / EchoMBDS-View 操作与运动回放</strong><p>本例素材包含工程打开、求解设置、进度与回放画面；仿真时长 {{ selected.duration }} 秒，{{ selected.steps }} 个积分步。</p><p v-if="selected.warning" class="case-warning" role="note">{{ selected.warning }}</p></div>
          </article>
          <aside class="instance-directory"><header><strong>实例目录</strong><span>{{ filtered.length }} / {{ instances.length }}</span></header><div ref="list" class="instance-list"><button v-for="item in filtered" :key="item.id" :aria-current="item.id === selected.id ? 'true' : undefined" @click="choose(item)"><img :src="media(item, 'poster.jpg')" alt="" loading="lazy" /><span><strong>{{ item.id }}　{{ item.title }}</strong><small>{{ item.category }} · 完整操作 / 动画</small><small v-if="item.warning" class="case-warning">接触待复核</small></span></button><p v-if="!filtered.length" class="empty-results">未找到匹配实例，请调整关键词或分类。</p></div></aside>
        </div>
      </div>
    </section>
    <CaseVideoDialog ref="dialog" />
  </main>
</template>

<style scoped>
.cases-page { color:#0d223a; }
.cases-page section[id] { scroll-margin-top:90px; }
.eyebrow { display:block; font-size:11px; font-weight:800; letter-spacing:.18em; color:#0055df; margin-bottom:14px; }
.cases-hero { padding:64px 0 66px; color:white; background:linear-gradient(90deg,#071b33,#0d3358); position:relative; }
.cases-hero::before { content:''; position:absolute; inset:0; background-image:linear-gradient(#3c7ca017 1px,transparent 1px),linear-gradient(90deg,#3c7ca017 1px,transparent 1px); background-size:54px 54px; pointer-events:none; }
.hero-layout { display:grid; grid-template-columns:1.08fr 1fr; gap:80px; align-items:center; position:relative; }
.breadcrumb { display:flex; gap:12px; font-size:11px; color:#9dd8ff; margin-bottom:42px; }
a { color:inherit; text-decoration:none; }
.cases-hero .eyebrow,.instance-library .eyebrow { color:#36d4ff; }
h1 { margin:0 0 22px; font-size:clamp(34px,3.7vw,52px); letter-spacing:-.05em; line-height:1.2; }
.hero-copy p { color:#c0d5e9; font-size:15px; line-height:1.85; margin:0; }
.hero-actions { display:flex; flex-wrap:wrap; gap:12px; margin-top:30px; }
.hero-actions a { padding:14px 17px; border:1px solid #4097be; border-radius:5px; font-size:13px; font-weight:700; }
.hero-actions .primary { background:#1476ef; border-color:#1476ef; }
.hero-preview { margin:0; position:relative; border:1px solid #3b83a4; border-radius:10px; }
.hero-preview img { display:block; width:100%; aspect-ratio:1.72; object-fit:cover; border-radius:10px; }
.hero-preview figcaption { position:absolute; bottom:18px; left:18px; padding:12px; color:#d5f2ff; background:#061c2ee8; border:1px solid #3b83a4; border-radius:4px; font-size:12px; }
.instance-count { position:absolute; right:-24px; top:-26px; width:110px; height:110px; border:1px solid #38c9f3; border-radius:50%; background:#0b2b50; display:flex; align-items:center; justify-content:center; flex-direction:column; font-size:11px; gap:2px; }
.instance-count b { font-size:36px; }
.section-nav { background:#fff; border-bottom:1px solid #dce5ef; }
.section-nav > div { display:flex; gap:34px; overflow-x:auto; scrollbar-width:thin; }
.section-nav a { flex:none; white-space:nowrap; }
.section-nav a { padding:23px 0 20px; font-size:13px; font-weight:700; color:#557c9e; border-bottom:3px solid transparent; }
.section-nav a:first-child { border-color:#1457c8; color:#0055df; }
.section-nav a:hover { color:#0055df; }
.case-section { padding:74px 0; background:#f5f8fb; }
#agent-cases,#scenario-cases { background:#e8f0f8; }
.section-heading { display:flex; align-items:end; justify-content:space-between; gap:20px; margin-bottom:36px; }
h2 { font-size:30px; line-height:1.25; margin:0; letter-spacing:-.04em; }
.section-heading small { color:#557c9e; font-size:11px; }
.demo-grid { display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:20px; }
.case-card { display:flex; flex-direction:column; min-width:0; padding:0; overflow:hidden; border:1px solid #d4e1ef; border-radius:8px; background:white; color:inherit; text-align:left; font:inherit; cursor:pointer; box-shadow:0 12px 30px #0d2c5010; transition:transform .2s,border-color .2s; }
.case-card:hover { transform:translateY(-4px); border-color:#23b7e5; }
.card-preview { display:block; position:relative; flex:none; width:100%; aspect-ratio:16/9; background:#10191c; }
.card-preview img { position:absolute; inset:0; width:100%; height:100%; object-fit:cover; display:block; }
.tag { position:absolute; left:13px; top:13px; border:1px solid #53bce0; border-radius:20px; padding:6px 9px; font-size:10px; color:#e5faff; background:#052640e8; }
.duration { position:absolute; right:13px; bottom:13px; padding:5px 8px; border-radius:4px; color:#e5faff; background:#052640e8; font-size:11px; font-variant-numeric:tabular-nums; }
.play-icon { position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); display:grid; place-items:center; width:50px; height:50px; border-radius:50%; border:1px solid #a1c0d2; background:#062843bb; color:white; padding-left:3px; }
.card-copy { padding:22px 20px; display:flex; flex-direction:column; gap:12px; flex:1; }
.card-copy strong { font-size:17px; line-height:1.5; }
.card-copy > span { font-size:12px; line-height:1.8; color:#597c9e; }
.card-copy .watch { color:#0055df; font-weight:700; margin-top:auto; padding-top:4px; }
.instance-library { background:linear-gradient(135deg,#061a30,#0d3053); color:white; padding:76px 0; }
.instance-library .section-heading small { color:#8acdf2; }
.library-filters { display:flex; justify-content:space-between; gap:22px; margin-bottom:20px; }
.category-filters { display:flex; flex-wrap:wrap; gap:8px; }
button,select,input { font:inherit; }
.category-filters button { border:1px solid #346181; padding:9px 12px; border-radius:24px; color:#b7daf1; background:transparent; font-size:11px; cursor:pointer; }
.category-filters button[aria-pressed=true] { background:#1476ef; color:white; border-color:#1476ef; }
.library-filters input { min-width:0; width:300px; padding:10px 14px; background:#041c30; color:white; border:1px solid #3e708c; border-radius:4px; font-size:12px; }
.library-filters input::placeholder { color:#87b7d4; }
.library-layout { display:grid; grid-template-columns:minmax(0,2.6fr) minmax(280px,1fr); gap:18px; align-items:stretch; }
.library-player,.instance-directory { min-width:0; border:1px solid #345e7b; border-radius:8px; background:#071e34; overflow:hidden; }
.player-heading { display:flex; justify-content:space-between; align-items:center; padding:20px; gap:14px; }
.player-heading h3 { font-size:18px; margin:0; }
.player-heading > span { color:#8acdf2; font-size:11px; overflow-wrap:anywhere; text-align:right; }
.instance-poster { position:relative; display:block; width:100%; border:0; padding:0; background:#151b1d; cursor:pointer; }
.instance-poster img,.instance-video { display:block; width:100%; aspect-ratio:1.8; object-fit:contain; background:#151b1d; }
.instance-poster .play-icon { width:60px; height:60px; }
.player-controls { display:flex; flex-wrap:wrap; gap:8px; padding:16px 20px; }
.player-controls button,.player-controls select { background:#0c3456; color:#d0eaff; border:1px solid #356683; border-radius:4px; padding:10px 12px; font-size:11px; cursor:pointer; }
.player-controls button[aria-pressed=true] { border-color:#27bce9; background:#10638e; color:white; }
.player-description { border-top:1px solid #294761; padding:20px; font-size:13px; }
.player-description p { color:#9cc8e3; font-size:12px; line-height:1.8; margin:10px 0 0; }
.instance-directory { padding:16px; display:flex; flex-direction:column; }
.instance-directory > header { display:flex; justify-content:space-between; margin-bottom:14px; font-size:13px; }
.instance-directory > header span { color:#8acdf2; font-size:12px; }
.instance-list { position:relative; max-height:530px; flex:1; overflow:auto; scrollbar-width:thin; scrollbar-color:#346181 #071e34; }
.instance-list button { width:100%; display:flex; align-items:center; gap:12px; padding:8px; border:1px solid transparent; border-radius:5px; background:transparent; color:white; text-align:left; cursor:pointer; }
.instance-list button[aria-current=true] { background:#0d385a; border-color:#168ec4; }
.instance-list img { width:72px; aspect-ratio:1.4; object-fit:cover; border-radius:3px; }
.instance-list button > span { min-width:0; }
.instance-list strong { display:block; font-size:12px; line-height:1.6; }
.instance-list small { display:block; color:#8fc6e8; font-size:10px; margin-top:5px; }
.case-warning,.player-description .case-warning,.instance-list .case-warning { color:#ffc578; }
.library-warning { margin:18px 0 0; font-size:11px; }
.empty-results { color:#b0cde1; font-size:13px; line-height:1.8; }
@media(max-width:1000px) { .hero-layout { gap:35px; } .instance-count { right:-12px; } .library-layout { grid-template-columns:minmax(0,1.8fr) minmax(250px,1fr); } }
@media(max-width:900px) {
  .hero-layout { grid-template-columns:1fr; gap:32px; } .cases-hero { padding:30px 0 40px; } .breadcrumb { margin-bottom:28px; }
  .hero-copy p { font-size:13px; } .hero-actions { margin-top:24px; } .hero-actions a { font-size:12px; padding:13px 12px; }
  .hero-preview { margin-top:0; } .instance-count { width:78px; height:78px; right:-10px; top:-14px; font-size:9px; } .instance-count b { font-size:29px; }
  .hero-preview figcaption { font-size:11px; padding:10px; } .section-nav > div { gap:16px; justify-content:space-between; }
  .section-nav a { font-size:10px; white-space:nowrap; padding:20px 0 16px; }
  .case-section,.instance-library { padding:54px 0; } .section-heading { align-items:start; flex-direction:column; gap:14px; margin-bottom:28px; }
  h2 { font-size:26px; } .demo-grid { grid-template-columns:1fr; gap:16px; } .card-copy { padding:20px; }
  .library-filters { flex-direction:column; gap:12px; } .category-filters { gap:6px; } .category-filters button { font-size:10px; padding:8px 9px; }
  .library-filters input { width:100%; } .library-layout { grid-template-columns:1fr; gap:18px; }
  .player-heading { padding:18px 20px; } .player-heading h3 { font-size:16px; } .player-heading > span { font-size:10px; max-width:46%; }
  .instance-poster img,.instance-video { aspect-ratio:1.5; } .instance-list { max-height:360px; flex:auto; } .instance-directory { padding:16px; }
  .player-controls { padding:16px 20px; } .player-controls button,.player-controls select { padding:10px 11px; }
}
@media(prefers-reduced-motion:reduce) { .case-card { transition:none; } }
</style>
