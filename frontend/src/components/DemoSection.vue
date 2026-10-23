<script setup>
import { nextTick, onBeforeUnmount, ref } from "vue";

import mainPoster from "../assets/applications/passenger-960.jpg";
import embodiedRobotPoster from "../assets/cases/embodied-robot.jpg";
import extraterrestrialPoster from "../assets/cases/extraterrestrial-vehicle.jpg";
import trackedPoster from "../assets/cases/tracked-vehicle.jpg";
import aircraftImage from "../assets/models/aircraft.jpg";
import humanoidImage from "../assets/models/humanoid-robot.jpg";
import robotDogImage from "../assets/models/robot-dog.jpg";
import trackedVariantImage from "../assets/models/tracked-vehicle-variant.jpg";


const mainVideo = ref(null);
const mainPlaying = ref(false);
const caseDialog = ref(null);
const selectedCase = ref(null);

const secondaryCases = [
  {
    title: "履带车崎岖地形动力学仿真",
    object: "履带车辆",
    target: "崎岖地形运动仿真与结果查看",
    type: "特种车辆动力学",
    video: "/media/tracked-vehicle.mp4",
    poster: trackedPoster,
  },
  {
    title: "火星车地形动力学仿真",
    object: "六轮火星车",
    target: "非结构地形运动仿真与结果查看",
    type: "地外车辆动力学",
    video: "/media/extraterrestrial-vehicle.mp4",
    poster: extraterrestrialPoster,
  },
  {
    title: "具身机器人联合仿真结果回放",
    object: "人形机器人",
    target: "控制算法与多体模型联合仿真",
    type: "控制—多体联合仿真",
    video: "/media/embodied-robot.mp4",
    poster: embodiedRobotPoster,
    extension: true,
  },
];

const modelExamples = [
  {
    title: "履带车辆",
    note: "特种车辆模型",
    image: trackedVariantImage,
    alt: "EchoSim 中的履带车辆仿真模型",
  },
  {
    title: "人形机器人",
    note: "多体动力学扩展",
    image: humanoidImage,
    alt: "EchoSim 中的人形机器人仿真模型",
  },
  {
    title: "机器狗",
    note: "多体动力学扩展",
    image: robotDogImage,
    alt: "EchoSim 中的机器狗仿真模型",
  },
  {
    title: "飞行器",
    note: "多体动力学扩展",
    image: aircraftImage,
    alt: "EchoSim 中的飞行器仿真模型",
  },
];

async function playMainCase() {
  mainPlaying.value = true;
  await nextTick();
  mainVideo.value?.play().catch(() => undefined);
}

async function openCase(caseItem) {
  selectedCase.value = caseItem;
  await nextTick();
  caseDialog.value?.showModal();
  document.body.classList.add("dialog-open");
}

function closeCase() {
  caseDialog.value?.close();
}

function handleDialogClosed() {
  selectedCase.value = null;
  document.body.classList.remove("dialog-open");
}

onBeforeUnmount(() => document.body.classList.remove("dialog-open"));
</script>

<template>
  <section id="demo" class="demo-section homepage-section" aria-labelledby="demo-title">
    <div class="demo-inner section-inner">
      <header class="demo-heading">
        <span class="section-eyebrow">CASE DEMONSTRATION</span>
        <h2 id="demo-title" class="section-title">看见运动，也看清系统关系</h2>
        <p class="section-description">
          通过真实仿真案例观察车辆与多体系统的运动响应，理解模型、工况和结果之间的关系。
        </p>
      </header>

      <article class="main-case" aria-labelledby="main-case-title">
        <div class="main-media">
          <video
            v-if="mainPlaying"
            ref="mainVideo"
            class="main-video"
            src="/media/vehicle-comparison.mp4"
            :poster="mainPoster"
            controls
            playsinline
            preload="metadata"
          >
            您的浏览器暂不支持视频播放。
          </video>
          <template v-else>
            <img :src="mainPoster" alt="测试道路上的银色轿车" />
            <div class="main-media-shade" aria-hidden="true"></div>
            <button class="main-play-button" type="button" @click="playMainCase">
              <span class="large-play-icon" aria-hidden="true">▶</span>
              <span>播放案例</span>
            </button>
          </template>
          <span class="duration-badge">05:00</span>
        </div>

        <div class="main-case-content">
          <div class="main-case-heading">
            <span>FEATURED CASE</span>
            <h3 id="main-case-title">车型仿真结果对标验证</h3>
            <p>
              基于统一工况与通道映射，对比 EchoVehicle 与 CarSim、TruckSim
              的整车动力学结果，通过响应曲线和最大归一化误差验证模型一致性。
            </p>
          </div>

          <dl class="case-facts">
            <div>
              <dt>对象</dt>
              <dd>12 款单车、带挂及多轴车型</dd>
            </div>
            <div>
              <dt>目标</dt>
              <dd>跨平台仿真结果一致性验证</dd>
            </div>
            <div>
              <dt>类型</dt>
              <dd>整车动力学模型对标</dd>
            </div>
          </dl>

          <button class="full-demo-button" type="button" @click="playMainCase">
            <span class="button-play-icon" aria-hidden="true">▶</span>
            <span>观看对比报告</span>
            <small>视频 5:00</small>
          </button>
        </div>
      </article>

      <div class="secondary-heading">
        <div>
          <span>MORE CASES</span>
          <h3>更多仿真案例</h3>
        </div>
        <p>点击卡片，在当前页面内观看完整案例。</p>
      </div>

      <div class="case-grid">
        <button
          v-for="caseItem in secondaryCases"
          :key="caseItem.title"
          class="case-card"
          :class="{ 'extension-case': caseItem.extension }"
          type="button"
          :aria-label="`播放${caseItem.title}`"
          @click="openCase(caseItem)"
        >
          <span class="case-preview">
            <img
              v-if="caseItem.poster"
              :src="caseItem.poster"
              :alt="`${caseItem.title}封面`"
              loading="lazy"
            />
            <video
              v-else
              :src="caseItem.video"
              muted
              playsinline
              preload="metadata"
              aria-hidden="true"
            ></video>
            <span class="case-preview-shade" aria-hidden="true"></span>
            <span class="case-play-icon" aria-hidden="true">▶</span>
            <span v-if="caseItem.extension" class="extension-badge">扩展能力</span>
          </span>
          <span class="case-body">
            <strong>{{ caseItem.title }}</strong>
            <span class="case-meta"><b>对象</b>{{ caseItem.object }}</span>
            <span class="case-meta"><b>目标</b>{{ caseItem.target }}</span>
            <span class="case-meta"><b>类型</b>{{ caseItem.type }}</span>
          </span>
        </button>
      </div>

      <div class="model-gallery" aria-labelledby="model-gallery-title">
        <div class="model-gallery-copy">
          <span>MODEL EXAMPLES</span>
          <h3 id="model-gallery-title">更多模型示例</h3>
          <p>以车辆仿真为核心，同时展示多体动力学建模能力在其他对象上的延展。</p>
        </div>
        <div class="model-grid">
          <figure v-for="model in modelExamples" :key="model.title">
            <img :src="model.image" :alt="model.alt" loading="lazy" />
            <figcaption>
              <strong>{{ model.title }}</strong>
              <span>{{ model.note }}</span>
            </figcaption>
          </figure>
        </div>
      </div>
    </div>

    <dialog
      ref="caseDialog"
      class="case-dialog"
      aria-labelledby="case-dialog-title"
      @click.self="closeCase"
      @close="handleDialogClosed"
    >
      <div v-if="selectedCase" class="dialog-panel">
        <header>
          <div>
            <span>{{ selectedCase.type }}</span>
            <h3 id="case-dialog-title">{{ selectedCase.title }}</h3>
          </div>
          <button type="button" aria-label="关闭视频" @click="closeCase">×</button>
        </header>
        <video :src="selectedCase.video" :poster="selectedCase.poster" controls autoplay playsinline>
          您的浏览器暂不支持视频播放。
        </video>
        <dl class="dialog-facts">
          <div><dt>对象</dt><dd>{{ selectedCase.object }}</dd></div>
          <div><dt>验证目标</dt><dd>{{ selectedCase.target }}</dd></div>
          <div><dt>仿真类型</dt><dd>{{ selectedCase.type }}</dd></div>
        </dl>
      </div>
    </dialog>
  </section>
</template>

<style scoped>
.demo-section {
  --section-eyebrow-color: #63c7ec;
  --section-title-color: #ffffff;
  --section-description-color: #a9bfd6;
  position: relative;
  overflow: hidden;
  background:
    radial-gradient(circle at 87% 14%, rgb(20 118 239 / 18%), transparent 26%),
    linear-gradient(145deg, #06182f 0%, #082a4d 58%, #061b35 100%);
  color: #ffffff;
}

.demo-section::before {
  position: absolute;
  inset: 0;
  opacity: 0.12;
  background-image:
    linear-gradient(rgb(80 172 224 / 24%) 1px, transparent 1px),
    linear-gradient(90deg, rgb(80 172 224 / 24%) 1px, transparent 1px);
  background-size: 54px 54px;
  content: "";
  pointer-events: none;
  -webkit-mask-image: linear-gradient(90deg, transparent, #000, transparent);
  mask-image: linear-gradient(90deg, transparent, #000, transparent);
}

.demo-inner {
  position: relative;
}

.demo-heading {
  max-width: 800px;
}

.main-case {
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(320px, 0.72fr);
  overflow: hidden;
  margin-top: clamp(34px, 4vw, 48px);
  border: 1px solid rgb(113 190 229 / 25%);
  border-radius: 10px;
  background: rgb(6 30 57 / 84%);
  box-shadow: 0 24px 60px rgb(0 8 23 / 30%);
}

.main-media {
  position: relative;
  min-width: 0;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: #020d1a;
}

.main-media > img,
.main-video {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.main-media > img {
  filter: saturate(0.82) contrast(1.08) brightness(0.8);
}

.main-media-shade {
  position: absolute;
  inset: 0;
  background:
    linear-gradient(180deg, transparent 54%, rgb(2 13 27 / 68%)),
    radial-gradient(circle at center, transparent 20%, rgb(1 9 19 / 20%));
}

.main-play-button {
  position: absolute;
  inset: 0;
  display: grid;
  place-content: center;
  justify-items: center;
  border: 0;
  gap: 12px;
  background: transparent;
  color: #ffffff;
  cursor: pointer;
  font: inherit;
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 0.04em;
}

.large-play-icon {
  display: grid;
  width: 66px;
  height: 66px;
  place-items: center;
  padding-left: 4px;
  border: 1px solid rgb(255 255 255 / 78%);
  border-radius: 50%;
  background: rgb(6 31 61 / 56%);
  box-shadow: 0 12px 34px rgb(0 10 26 / 36%);
  backdrop-filter: blur(10px);
  transition: background 180ms ease, transform 180ms ease;
}

.main-play-button:hover .large-play-icon,
.main-play-button:focus-visible .large-play-icon {
  background: #1476ef;
  transform: scale(1.06);
}

.duration-badge {
  position: absolute;
  right: 14px;
  bottom: 14px;
  padding: 5px 8px;
  border-radius: 4px;
  background: rgb(2 14 29 / 76%);
  color: #dceaf6;
  font-size: 11px;
  font-variant-numeric: tabular-nums;
  pointer-events: none;
}

.main-case-content {
  display: flex;
  min-width: 0;
  padding: clamp(26px, 3vw, 42px);
  flex-direction: column;
}

.main-case-heading > span,
.secondary-heading > div > span,
.model-gallery-copy > span {
  color: #63c7ec;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.16em;
}

.main-case-heading h3 {
  margin: 10px 0 0;
  font-size: clamp(26px, 2.6vw, 38px);
  letter-spacing: -0.045em;
}

.main-case-heading p {
  margin: 14px 0 0;
  color: #9fb7cf;
  font-size: 13px;
  line-height: 1.75;
}

.case-facts,
.dialog-facts {
  display: grid;
  padding: 0;
  margin: 26px 0 0;
  gap: 0;
}

.case-facts div,
.dialog-facts div {
  display: grid;
  grid-template-columns: 52px 1fr;
  padding: 10px 0;
  border-top: 1px solid rgb(129 176 213 / 18%);
}

.case-facts dt,
.dialog-facts dt {
  color: #6f8eab;
  font-size: 11px;
}

.case-facts dd,
.dialog-facts dd {
  margin: 0;
  color: #e8f3fc;
  font-size: 12px;
  font-weight: 650;
}

.full-demo-button {
  display: flex;
  align-items: center;
  align-self: flex-start;
  min-height: 46px;
  padding: 0 16px;
  margin-top: auto;
  gap: 9px;
  border: 1px solid rgb(85 176 227 / 52%);
  border-radius: 5px;
  background: rgb(20 118 239 / 14%);
  color: #ffffff;
  cursor: pointer;
  font: inherit;
  font-size: 13px;
  font-weight: 700;
  transition: border-color 180ms ease, background 180ms ease, transform 180ms ease;
}

.full-demo-button:hover,
.full-demo-button:focus-visible {
  border-color: #6ed3f5;
  background: #1476ef;
  transform: translateY(-1px);
}

.full-demo-button:focus {
  outline: 2px solid #23b7e5;
  outline-offset: 3px;
}

.button-play-icon {
  font-size: 10px;
}

.full-demo-button small {
  padding-left: 8px;
  border-left: 1px solid rgb(255 255 255 / 24%);
  color: #a9c1d6;
  font-size: 10px;
  font-weight: 500;
}

.secondary-heading {
  display: flex;
  align-items: end;
  justify-content: space-between;
  margin-top: clamp(44px, 5vw, 64px);
  gap: 24px;
}

.secondary-heading h3,
.model-gallery-copy h3 {
  margin: 7px 0 0;
  font-size: 22px;
  letter-spacing: -0.035em;
}

.secondary-heading p,
.model-gallery-copy p {
  margin: 0;
  color: #8fa9c2;
  font-size: 12px;
  line-height: 1.65;
}

.case-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  margin-top: 20px;
  gap: 14px;
}

.case-card {
  min-width: 0;
  overflow: hidden;
  padding: 0;
  border: 1px solid rgb(117 169 207 / 20%);
  border-radius: 7px;
  background: #0b2b50;
  color: #ffffff;
  cursor: pointer;
  font: inherit;
  text-align: left;
  transition: border-color 180ms ease, transform 180ms ease;
}

.case-card:hover,
.case-card:focus-visible {
  border-color: #43bde9;
  transform: translateY(-4px);
}

.case-preview {
  position: relative;
  display: block;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background:
    radial-gradient(circle at 48% 48%, rgb(21 104 172 / 48%), transparent 35%),
    #06182f;
}

.case-preview img,
.case-preview video {
  display: block;
  width: 100%;
  height: 100%;
  object-fit: cover;
  filter: saturate(0.78) brightness(0.8);
}

.case-preview-shade {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, transparent 45%, rgb(2 13 28 / 64%));
}

.case-play-icon {
  position: absolute;
  top: 50%;
  left: 50%;
  display: grid;
  width: 44px;
  height: 44px;
  place-items: center;
  padding-left: 3px;
  border: 1px solid rgb(255 255 255 / 70%);
  border-radius: 50%;
  background: rgb(5 27 53 / 58%);
  font-size: 11px;
  transform: translate(-50%, -50%);
}

.extension-badge {
  position: absolute;
  top: 12px;
  left: 12px;
  padding: 5px 8px;
  border: 1px solid rgb(111 202 237 / 34%);
  border-radius: 999px;
  background: rgb(5 31 59 / 76%);
  color: #8cdbf5;
  font-size: 9px;
  font-weight: 700;
}

.case-body {
  display: grid;
  padding: 18px;
  gap: 7px;
}

.case-body > strong {
  margin-bottom: 6px;
  font-size: 16px;
  letter-spacing: -0.025em;
}

.case-meta {
  display: grid;
  grid-template-columns: 38px 1fr;
  color: #9fb5ca;
  font-size: 10px;
  line-height: 1.45;
}

.case-meta b {
  color: #6e90ad;
  font-weight: 500;
}

.extension-case {
  background: #0a2747;
}

.model-gallery {
  display: grid;
  grid-template-columns: minmax(190px, 0.48fr) minmax(0, 1.52fr);
  align-items: center;
  padding: 24px;
  margin-top: 20px;
  gap: 28px;
  border: 1px solid rgb(115 169 207 / 16%);
  border-radius: 7px;
  background: rgb(4 23 45 / 52%);
}

.model-gallery-copy p {
  margin-top: 10px;
}

.model-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
}

.model-grid figure {
  min-width: 0;
  overflow: hidden;
  margin: 0;
  border: 1px solid rgb(111 162 199 / 18%);
  border-radius: 5px;
  background: #081f3a;
}

.model-grid img {
  display: block;
  width: 100%;
  aspect-ratio: 1.5;
  object-fit: cover;
}

.model-grid figcaption {
  display: grid;
  padding: 10px;
  gap: 3px;
}

.model-grid strong {
  font-size: 11px;
}

.model-grid span {
  color: #7895b0;
  font-size: 9px;
}

.case-dialog {
  width: min(calc(100% - 40px), 980px);
  max-width: none;
  padding: 0;
  overflow: hidden;
  border: 1px solid #315f87;
  border-radius: 9px;
  background: #06182f;
  color: #ffffff;
  box-shadow: 0 28px 90px rgb(0 7 18 / 62%);
}

.case-dialog::backdrop {
  background: rgb(1 8 18 / 82%);
  backdrop-filter: blur(8px);
}

.dialog-panel header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 18px 20px;
  gap: 20px;
}

.dialog-panel header span {
  color: #63c7ec;
  font-size: 9px;
  font-weight: 800;
  letter-spacing: 0.12em;
}

.dialog-panel header h3 {
  margin: 5px 0 0;
  font-size: 20px;
}

.dialog-panel header button {
  width: 38px;
  height: 38px;
  border: 1px solid rgb(130 183 220 / 34%);
  border-radius: 50%;
  background: transparent;
  color: #ffffff;
  cursor: pointer;
  font-size: 25px;
  font-weight: 300;
  line-height: 1;
}

.dialog-panel video {
  display: block;
  width: 100%;
  max-height: 68vh;
  aspect-ratio: 16 / 9;
  background: #000814;
}

.dialog-facts {
  grid-template-columns: repeat(3, minmax(0, 1fr));
  padding: 4px 20px 18px;
  margin-top: 0;
  gap: 16px;
}

.dialog-facts div {
  grid-template-columns: 1fr;
  gap: 5px;
}

@media (max-width: 980px) {
  .main-case {
    grid-template-columns: 1fr;
  }

  .main-case-content {
    gap: 4px;
  }

  .full-demo-button {
    margin-top: 24px;
  }

  .case-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .extension-case {
    grid-column: 1 / -1;
  }

  .model-gallery {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 680px) {
  .main-case {
    margin-top: 28px;
  }

  .main-case-content {
    padding: 24px 20px;
  }

  .large-play-icon {
    width: 54px;
    height: 54px;
  }

  .secondary-heading {
    align-items: start;
    margin-top: 42px;
    flex-direction: column;
    gap: 8px;
  }

  .case-grid {
    grid-template-columns: 1fr;
  }

  .extension-case {
    grid-column: auto;
  }

  .case-preview {
    aspect-ratio: 1.75;
  }

  .model-gallery {
    padding: 20px;
  }

  .model-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }

  .dialog-panel header {
    padding: 14px 16px;
  }

  .dialog-facts {
    grid-template-columns: 1fr;
    gap: 0;
  }
}
</style>
