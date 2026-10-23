<script setup>
import modelViewImage from "../assets/technology/adams-model-view.jpg";
import modelWireframeImage from "../assets/technology/adams-model-wireframe.jpg";
import validationImage from "../assets/technology/validation-curves.jpg";
import adamsStep1 from "../assets/technology/adams-flow/step-1.jpg";
import adamsStep2 from "../assets/technology/adams-flow/step-2.jpg";
import adamsStep3 from "../assets/technology/adams-flow/step-3.jpg";
import adamsStep4 from "../assets/technology/adams-flow/step-4.jpg";
import adamsStep5 from "../assets/technology/adams-flow/step-5.jpg";
import adamsStep6 from "../assets/technology/adams-flow/step-6.jpg";


const adamsFlow = [
  {
    index: "01",
    title: "导入结果",
    description: "查看导入后的 ADAMS/Car 车辆模型与部件信息。",
    image: adamsStep1,
    alt: "导入后的 ADAMS/Car 简化车辆模型与部件信息",
  },
  {
    index: "02",
    title: "结构检查",
    description: "检查导入模型的装配结构、部件来源与属性。",
    image: adamsStep2,
    alt: "工程工作台中的 ADAMS/Car 车辆线框模型与部件属性",
  },
  {
    index: "03",
    title: "详细模型重建",
    description: "将导入模型重建为包含底盘、悬架与车轮部件的详细车辆模型。",
    image: adamsStep3,
    alt: "重建后的车辆底盘、悬架与车轮详细模型",
  },
  {
    index: "04",
    title: "运行模型查看",
    description: "在运行工作台中查看用于后续计算的车辆模型。",
    image: adamsStep4,
    alt: "运行工作台中的简化车辆模型",
  },
  {
    index: "05",
    title: "单移线结果对比",
    description: "对比 ADAMS/Car 与本地求解在单移线工况下的多通道响应。",
    image: adamsStep5,
    alt: "ADAMS/Car 与本地求解的单移线工况多通道对比曲线",
  },
  {
    index: "06",
    title: "中心区转向结果对比",
    description: "对比相同输入回放下的转向、车速、横摆和侧向加速度等结果。",
    image: adamsStep6,
    alt: "ADAMS/Car 与本地求解的中心区转向工况多通道对比曲线",
  },
];
</script>

<template>
  <section id="technology" class="technology-section homepage-section" aria-labelledby="technology-title">
    <div class="technology-inner section-inner">
      <header class="technology-heading">
        <span class="section-eyebrow">TECHNOLOGY</span>
        <h2 id="technology-title" class="section-title">模型导入、求解与结果对比</h2>
        <p class="section-description">
          面向整车与底盘多体动力学，展示 ADAMS/Car 模型导入、模型重建、<br class="desktop-break" />
          求解计算与多通道结果对比流程。
        </p>
      </header>

      <ul class="technology-topics" aria-label="技术能力主题">
        <li>车辆模型导入与重建</li>
        <li>整车与底盘多体动力学</li>
        <li>ADAMS/Car 模型对接</li>
        <li>求解结果与曲线对比</li>
      </ul>

      <div class="technology-grid">
        <article class="technology-feature">
          <div class="feature-image-wrap">
            <img :src="modelViewImage" alt="工程工作台中重建后的车辆底盘多体动力学模型" />
          </div>
          <p>在工程工作台中查看重建后的整车与底盘多体动力学模型，并衔接后续求解与结果分析。</p>
        </article>

        <div class="technology-evidence">
          <article class="evidence-card evidence-model">
            <div>
              <h3>ADAMS/Car 模型导入与重建</h3>
              <p>导入 ADAMS/Car 车辆模型，并在工程工作台中完成结构检查与详细模型重建。</p>
            </div>
            <div class="model-compare" aria-label="模型对接示意">
              <figure>
                <img :src="modelWireframeImage" alt="工程工作台中导入的 ADAMS/Car 车辆线框模型" />
                <figcaption>导入的 ADAMS/Car 模型</figcaption>
              </figure>
              <span aria-hidden="true">›</span>
              <figure>
                <img :src="modelViewImage" alt="工程工作台中重建后的车辆仿真模型" />
                <figcaption>重建后的车辆仿真模型</figcaption>
              </figure>
            </div>
          </article>

          <article class="evidence-card evidence-chart">
            <div>
              <h3>求解结果一致性对比</h3>
              <p>在相同输入工况下，对比 ADAMS/Car 与本地求解结果，通过多通道曲线和误差阈值检查结果一致性。</p>
            </div>
            <img :src="validationImage" alt="ADAMS/Car 与本地求解结果的多通道对比曲线" />
          </article>
        </div>
      </div>

      <details class="adams-flow">
        <summary>
          <span class="flow-summary-copy">
            <small>TECHNICAL EVIDENCE</small>
            <strong>查看 ADAMS/Car 模型导入、重建与结果对比</strong>
            <span>通过真实界面展示模型导入、结构检查、详细模型重建、运行模型查看及两类结果一致性对比。</span>
          </span>
          <span class="summary-action" aria-hidden="true">
            <span class="when-closed">展开详情</span>
            <span class="when-open">收起详情</span>
            <b>＋</b>
          </span>
        </summary>

        <ol class="adams-flow-grid">
          <li v-for="step in adamsFlow" :key="step.index">
            <figure>
              <img :src="step.image" :alt="step.alt" loading="lazy" />
              <figcaption>
                <span>{{ step.index }}</span>
                <div>
                  <strong>{{ step.title }}</strong>
                  <p>{{ step.description }}</p>
                </div>
              </figcaption>
            </figure>
          </li>
        </ol>
      </details>
    </div>
  </section>
</template>

<style scoped>
.technology-section {
  background: #f7fafc;
  color: #0d223a;
}

.technology-heading {
  max-width: 850px;
}

.technology-topics {
  display: flex;
  flex-wrap: wrap;
  padding: 0 0 12px;
  margin-top: 25px;
  gap: 10px clamp(20px, 3vw, 40px);
  border-bottom: 1px solid #dce5ef;
  list-style: none;
}

.technology-topics li {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #6d88a2;
  font-size: 12px;
  white-space: nowrap;
}

.technology-topics li::before {
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: #8ba7c6;
  content: "";
}

.technology-grid {
  display: grid;
  grid-template-columns: minmax(0, 1.5fr) minmax(300px, 0.86fr);
  gap: 18px;
  margin-top: 24px;
}

.technology-feature,
.evidence-card {
  border: 1px solid #dce5ef;
  border-radius: 5px;
  background: #ffffff;
  box-shadow: 0 9px 22px rgb(22 59 92 / 6%);
}

.technology-feature {
  padding: 14px;
}

.feature-image-wrap {
  overflow: hidden;
  border: 1px solid #e0e8ef;
  border-radius: 3px;
  background: #14263c;
}

.feature-image-wrap img {
  display: block;
  width: 100%;
  aspect-ratio: 1.66;
  object-fit: cover;
}

.technology-feature > p {
  margin: 12px 2px 0;
  color: #6b829b;
  font-size: 12px;
  line-height: 1.65;
}

.technology-evidence {
  display: grid;
  gap: 18px;
}

.evidence-card {
  min-width: 0;
  padding: 15px;
}

.evidence-card h3 {
  margin: 0;
  color: #123b65;
  font-size: 15px;
  font-weight: 720;
  line-height: 1.35;
}

.evidence-card p {
  margin: 6px 0 0;
  color: #6b829b;
  font-size: 11px;
  line-height: 1.55;
}

.model-compare {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 18px minmax(0, 1fr);
  align-items: center;
  gap: 5px;
  margin-top: 12px;
}

.model-compare figure {
  min-width: 0;
  margin: 0;
}

.model-compare img {
  display: block;
  width: 100%;
  aspect-ratio: 1.55;
  border: 1px solid #e0e8ef;
  border-radius: 3px;
  object-fit: cover;
}

.model-compare figcaption {
  margin-top: 4px;
  color: #48698c;
  font-size: 10px;
  text-align: center;
}

.model-compare > span {
  color: #1476ef;
  font-size: 24px;
  text-align: center;
}

.evidence-chart img {
  display: block;
  width: 100%;
  margin-top: 11px;
  aspect-ratio: 1.75;
  border: 1px solid #e0e8ef;
  border-radius: 3px;
  object-fit: cover;
}

.adams-flow {
  overflow: hidden;
  margin-top: 22px;
  border: 1px solid #d7e3ed;
  border-radius: 7px;
  background: #ffffff;
  box-shadow: 0 9px 22px rgb(22 59 92 / 5%);
}

.adams-flow summary {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 21px 24px;
  gap: 24px;
  cursor: pointer;
  list-style: none;
}

.adams-flow summary::-webkit-details-marker {
  display: none;
}

.flow-summary-copy {
  display: grid;
  gap: 5px;
}

.flow-summary-copy small {
  color: #1476ef;
  font-size: 9px;
  font-weight: 800;
  letter-spacing: 0.15em;
}

.flow-summary-copy strong {
  color: #123b65;
  font-size: 17px;
}

.flow-summary-copy > span {
  color: #758da5;
  font-size: 11px;
  line-height: 1.6;
}

.summary-action {
  display: flex;
  align-items: center;
  flex: none;
  gap: 10px;
  color: #457091;
  font-size: 11px;
  font-weight: 650;
}

.summary-action b {
  display: grid;
  width: 30px;
  height: 30px;
  place-items: center;
  border: 1px solid #c8dae7;
  border-radius: 50%;
  color: #1476ef;
  font-size: 18px;
  font-weight: 400;
  transition: transform 180ms ease;
}

.summary-action .when-open {
  display: none;
}

.adams-flow[open] .summary-action .when-closed {
  display: none;
}

.adams-flow[open] .summary-action .when-open {
  display: inline;
}

.adams-flow[open] .summary-action b {
  transform: rotate(45deg);
}

.adams-flow-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  padding: 0 24px 24px;
  margin: 0;
  gap: 14px;
  list-style: none;
}

.adams-flow-grid li {
  min-width: 0;
}

.adams-flow-grid figure {
  height: 100%;
  overflow: hidden;
  margin: 0;
  border: 1px solid #dce5ef;
  border-radius: 5px;
  background: #f8fafc;
}

.adams-flow-grid img {
  display: block;
  width: 100%;
  aspect-ratio: 1.6;
  object-fit: cover;
}

.adams-flow-grid figcaption {
  display: grid;
  grid-template-columns: 28px 1fr;
  padding: 13px;
  gap: 9px;
}

.adams-flow-grid figcaption > span {
  color: #ff3b30;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.06em;
}

.adams-flow-grid strong {
  display: block;
  color: #173c61;
  font-size: 13px;
}

.adams-flow-grid p {
  margin: 5px 0 0;
  color: #748ba2;
  font-size: 10px;
  line-height: 1.55;
}

@media (max-width: 900px) {
  .technology-grid {
    grid-template-columns: 1fr;
  }

  .adams-flow-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 680px) {
  .technology-topics {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px 16px;
  }

  .technology-topics li {
    white-space: normal;
  }

  .technology-grid {
    gap: 14px;
    margin-top: 18px;
  }

  .technology-evidence {
    gap: 14px;
  }

  .adams-flow summary {
    align-items: flex-start;
    padding: 18px;
  }

  .summary-action > span {
    display: none !important;
  }

  .adams-flow-grid {
    grid-template-columns: 1fr;
    padding: 0 18px 18px;
  }
}
</style>
