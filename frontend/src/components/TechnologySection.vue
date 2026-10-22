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
    title: "导入文件",
    description: "将已有车辆模型作为后续处理的起点。",
    image: adamsStep1,
    alt: "ADAMS 文件导入后的车辆模型界面",
  },
  {
    index: "02",
    title: "模型检查",
    description: "检查模型结构、连接关系与关键部件。",
    image: adamsStep2,
    alt: "车辆线框模型检查界面",
  },
  {
    index: "03",
    title: "求解设置",
    description: "确认求解对象并配置仿真条件。",
    image: adamsStep3,
    alt: "车辆底盘模型与求解设置界面",
  },
  {
    index: "04",
    title: "运行求解",
    description: "执行计算并观察模型运行状态。",
    image: adamsStep4,
    alt: "车辆模型运行求解界面",
  },
  {
    index: "05",
    title: "结果对比",
    description: "使用多组曲线检查结果变化与一致性。",
    image: adamsStep5,
    alt: "第一组仿真结果对比曲线",
  },
  {
    index: "06",
    title: "形成结论",
    description: "结合工况与曲线完成工程判断。",
    image: adamsStep6,
    alt: "第二组仿真结果对比曲线",
  },
];
</script>

<template>
  <section id="technology" class="technology-section homepage-section" aria-labelledby="technology-title">
    <div class="technology-inner section-inner">
      <header class="technology-heading">
        <span class="section-eyebrow">TECHNOLOGY</span>
        <h2 id="technology-title" class="section-title">精度、效率与工程可用性</h2>
        <p class="section-description">
          提供高精度的建模方法、高效稳定的求解器与开放的工程化能力，<br class="desktop-break" />
          支持从模型开发到算法验证的完整流程，满足实际研发场景需求。
        </p>
      </header>

      <ul class="technology-topics" aria-label="技术能力主题">
        <li>工程化建模环境</li>
        <li>仿真结果与数据分析</li>
        <li>与 ADAMS 的模型对接</li>
        <li>MIL / SIL / HIL 验证链路</li>
      </ul>

      <div class="technology-grid">
        <article class="technology-feature">
          <div class="feature-image-wrap">
            <img :src="modelViewImage" alt="车辆底盘多体动力学模型软件界面" />
          </div>
          <p>直观的工程化建模环境，支持整车与底盘多体动力学建模、参数化配置与结果查看。</p>
        </article>

        <div class="technology-evidence">
          <article class="evidence-card evidence-model">
            <div>
              <h3>高精度的模型对接与求解能力</h3>
              <p>支持与 ADAMS 等多体动力学软件中的模型对接，提供可靠的求解与复用基础。</p>
            </div>
            <div class="model-compare" aria-label="模型对接示意">
              <figure>
                <img :src="modelWireframeImage" alt="导入的车辆线框模型" />
                <figcaption>ADAMS 模型</figcaption>
              </figure>
              <span aria-hidden="true">›</span>
              <figure>
                <img :src="modelViewImage" alt="EchoSim 车辆模型" />
                <figcaption>EchoSim 仿真模型</figcaption>
              </figure>
            </div>
          </article>

          <article class="evidence-card evidence-chart">
            <div>
              <h3>仿真结果与工程验证</h3>
              <p>提供可追溯的曲线与数据分析工具，支持多组结果对比和工程验证。</p>
            </div>
            <img :src="validationImage" alt="仿真结果对比曲线" />
          </article>
        </div>
      </div>

      <details class="adams-flow">
        <summary>
          <span class="flow-summary-copy">
            <small>TECHNICAL WORKFLOW</small>
            <strong>查看 ADAMS 文件导入与求解的六步流程</strong>
            <span>从模型导入到结果判断，以真实界面串联完整操作路径。</span>
          </span>
          <span class="summary-action" aria-hidden="true">
            <span class="when-closed">展开流程</span>
            <span class="when-open">收起流程</span>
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
