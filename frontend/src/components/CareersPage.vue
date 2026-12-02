<script setup>
import { positions } from "../config/careers.js";

defineProps({ email: { type: String, required: true } });
</script>

<template>
  <main id="careers" class="careers-page">
    <section class="careers-hero" aria-labelledby="careers-title">
      <div class="careers-container">
        <nav class="breadcrumb" aria-label="当前位置">
          <a href="/#about">关于我们</a><span aria-hidden="true">›</span><span>加入我们</span>
        </nav>
        <div class="hero-layout">
          <div class="hero-copy">
            <span class="hero-eyebrow">CAREERS AT ECHOSIM</span>
            <h1 id="careers-title">与我们一起，<br />让模型驱动车辆研发</h1>
            <p>加入睿语智软，参与车辆仿真平台的研发与工程应用。</p>
            <a class="hero-link" href="#positions">查看开放岗位 <span aria-hidden="true">↓</span></a>
          </div>
          <div class="hero-visual">
            <img src="/images/hero/chassis-model.jpg" alt="车辆底盘工程模型" />
          </div>
        </div>
      </div>
    </section>

    <section class="work-section" aria-labelledby="work-title">
      <div class="careers-container">
        <h2 id="work-title" class="section-title">在这里，解决真实的工程问题</h2>
        <div class="work-grid">
          <article>
            <div class="work-card-heading"><span class="work-icon" aria-hidden="true"><span class="work-glyph glyph-car"></span></span><h3>车辆动力学</h3></div>
            <p>围绕整车动力学建模、仿真与分析，支撑车辆操稳、平顺、制动等关键性能的研发与改进。</p>
          </article>
          <article>
            <div class="work-card-heading"><span class="work-icon" aria-hidden="true"><span class="work-glyph glyph-code"></span></span><h3>工程软件研发</h3></div>
            <p>构建高效、可靠的车辆仿真软件，将工程方法与产品化能力结合，提升仿真工具的易用性与工程价值。</p>
          </article>
          <article>
            <div class="work-card-heading"><span class="work-icon" aria-hidden="true"><span class="work-glyph glyph-layers"></span></span><h3>仿真验证</h3></div>
            <p>建立仿真与试验的验证闭环，评估模型准确性与应用效果，推动仿真在研发流程中的落地与深化。</p>
          </article>
        </div>
      </div>
    </section>

    <section id="positions" class="positions-section" aria-labelledby="positions-title">
      <div class="careers-container">
        <div class="positions-heading">
          <div>
            <span class="section-eyebrow">OPEN POSITIONS</span>
            <h2 id="positions-title" class="section-title">开放岗位</h2>
            <p class="positions-intro">查看岗位要求，选择适合你的方向。</p>
          </div>
          <div class="positions-email">
            <span>投递邮箱</span>
            <a :href="`mailto:${email}`">{{ email }}</a>
          </div>
        </div>
        <div class="position-list">
          <details v-for="position in positions" :key="position.title" class="position-item">
            <summary><span>{{ position.title }}</span><span class="position-toggle" aria-hidden="true">＋</span></summary>
            <div class="position-detail">
              <h3>岗位要求</h3>
              <ul><li v-for="requirement in position.requirements" :key="requirement">{{ requirement }}</li></ul>
              <a :href="`mailto:${email}?subject=${encodeURIComponent(`应聘：${position.title}`)}`">应聘该岗位 <span aria-hidden="true">↗</span></a>
            </div>
          </details>
        </div>
      </div>
    </section>

    <section class="careers-cta" aria-labelledby="apply-title">
      <div class="careers-container">
        <span class="hero-eyebrow">JOIN ECHOSIM</span>
        <h2 id="apply-title">期待与你并肩，把仿真带进研发现场</h2>
        <p>欢迎通过邮件投递简历，并注明应聘岗位。</p>
        <a :href="`mailto:${email}?subject=${encodeURIComponent('应聘 EchoSim')}`">投递简历 <span aria-hidden="true">↗</span></a>
        <span class="apply-email">{{ email }}</span>
      </div>
    </section>
  </main>
</template>

<style scoped>
.careers-page { color: #0d223a; }
.careers-container { width: min(calc(100% - 48px), 1240px); margin-inline: auto; }
.careers-hero { overflow: hidden; background: radial-gradient(circle at 75% 60%, #103b6b 0, transparent 40%), #071a33; color: #fff; }
.breadcrumb { display: flex; align-items: center; gap: 12px; padding-top: 23px; color: #b4c8da; font-size: 13px; }
.breadcrumb a { color: inherit; text-decoration: none; }
.breadcrumb a:hover { color: #fff; text-decoration: underline; }
.hero-layout { display: grid; grid-template-columns: 1fr 0.85fr; align-items: center; min-height: 440px; gap: 28px; }
.hero-copy { position: relative; z-index: 1; padding-block: 56px 76px; }
.hero-eyebrow { color: #66ccee; font-size: 12px; font-weight: 800; letter-spacing: 0.15em; }
.hero-copy h1 { margin: 20px 0 0; font-size: clamp(36px, 4vw, 58px); line-height: 1.2; letter-spacing: -0.04em; }
.hero-copy p { max-width: 580px; margin: 22px 0 0; color: #c1d4e7; font-size: 17px; line-height: 1.8; }
.hero-link { display: inline-flex; gap: 16px; margin-top: 32px; padding: 13px 22px; border: 1px solid #5da9dd; border-radius: 6px; color: #fff; text-decoration: none; font-size: 14px; font-weight: 700; }
.hero-link:hover { background: rgb(35 183 229 / 14%); }
.hero-visual { position: relative; height: 340px; overflow: hidden; border: 1px solid rgb(125 190 229 / 28%); border-radius: 8px; background: #071a33; }
.hero-visual::after { position: absolute; inset: 0; background: linear-gradient(90deg, #071a33, transparent 35%); content: ""; pointer-events: none; }
.hero-visual img { display: block; width: 100%; height: 100%; object-fit: cover; transform: scale(1.45); }
.work-section { padding: 64px 0 70px; background: #f5f8fb; }
.work-section .section-title::after { display: block; width: 48px; height: 3px; margin-top: 16px; border-radius: 2px; background: #1457c8; content: ""; }
.work-grid { display: grid; grid-template-columns: repeat(3, 1fr); margin-top: 38px; }
.work-grid article { padding: 0 36px 0 0; }
.work-grid article + article { padding-left: 36px; border-left: 1px solid #dce5ef; }
.work-card-heading { display: flex; align-items: center; gap: 16px; }
.work-icon { display: grid; flex: 0 0 50px; width: 50px; height: 50px; place-items: center; border-radius: 8px; background: #e0efff; }
.work-glyph { display: block; width: 27px; height: 27px; background: #1457c8; -webkit-mask-position: center; mask-position: center; -webkit-mask-size: contain; mask-size: contain; -webkit-mask-repeat: no-repeat; mask-repeat: no-repeat; }
.glyph-car { -webkit-mask-image: url('/icons/car-front.svg'); mask-image: url('/icons/car-front.svg'); }
.glyph-code { -webkit-mask-image: url('/icons/code-xml.svg'); mask-image: url('/icons/code-xml.svg'); }
.glyph-layers { -webkit-mask-image: url('/icons/layers.svg'); mask-image: url('/icons/layers.svg'); }
.work-grid h3 { margin: 0; font-size: 22px; }
.work-grid p { margin: 18px 0 0; color: #49637d; font-size: 15px; line-height: 1.8; }
.positions-section { padding: 82px 0 100px; background: #fff; scroll-margin-top: 88px; }
.positions-heading { display: flex; justify-content: space-between; align-items: end; gap: 24px; margin-bottom: 34px; }
.positions-intro { margin: 14px 0 0; color: #69839f; }
.positions-email { display: grid; gap: 7px; padding-bottom: 2px; text-align: right; }
.positions-email span { color: #69839f; font-size: 13px; }
.positions-email a { color: #1457c8; font-size: 16px; font-weight: 700; text-decoration: none; white-space: nowrap; }
.positions-email a:hover { text-decoration: underline; }
.position-list { display: grid; gap: 14px; }
.position-item { border: 1px solid #dce5ef; border-radius: 8px; background: #fff; }
.position-item[open] { border-color: #7ab3ec; box-shadow: 0 14px 36px rgb(18 70 125 / 8%); }
.position-item summary { display: flex; justify-content: space-between; align-items: center; min-height: 72px; padding: 18px 26px; list-style: none; cursor: pointer; font-size: 20px; font-weight: 700; }
.position-item summary::-webkit-details-marker { display: none; }
.position-item summary:hover { color: #1457c8; }
.position-toggle { color: #1457c8; font-size: 24px; font-weight: 400; }
.position-item[open] .position-toggle { transform: rotate(45deg); }
.position-detail { padding: 22px 28px 30px; border-top: 1px solid #dce5ef; }
.position-detail h3 { margin: 0 0 18px; font-size: 17px; }
.position-detail ul { display: grid; gap: 12px; max-width: 1000px; padding-left: 22px; margin: 0; color: #49637d; line-height: 1.75; }
.position-detail li::marker { color: #1457c8; }
.position-detail a { display: inline-flex; gap: 12px; margin-top: 26px; color: #1457c8; font-weight: 700; text-decoration: none; }
.position-detail a:hover { text-decoration: underline; }
.careers-cta { padding: 72px 0 76px; background: radial-gradient(circle at 80% 70%, #0d4176, transparent 34%), #071a33; color: #fff; text-align: center; }
.careers-cta h2 { margin: 18px 0 0; font-size: clamp(30px, 3vw, 42px); }
.careers-cta p { margin: 18px 0 28px; color: #b9ccdd; }
.careers-cta a { display: inline-flex; gap: 18px; padding: 13px 28px; border-radius: 6px; background: #1457c8; color: #fff; font-weight: 700; text-decoration: none; }
.careers-cta a:hover { background: #1a6be7; }
.apply-email { display: block; margin-top: 16px; color: #9ab5d0; font-size: 13px; }
@media (max-width: 800px) {
  .hero-layout { grid-template-columns: 1fr; gap: 0; }
  .hero-copy { padding: 54px 0 36px; }
  .hero-visual { max-width: 600px; margin-bottom: 54px; }
  .work-grid { grid-template-columns: 1fr; gap: 26px; }
  .work-grid article, .work-grid article + article { padding: 0; border-left: 0; }
}
@media (max-width: 560px) {
  .careers-container { width: calc(100% - 40px); }
  .hero-copy h1 { font-size: 36px; }
  .hero-copy p { font-size: 15px; }
  .work-section, .positions-section { padding-block: 60px; }
  .positions-heading { display: grid; gap: 18px; }
  .positions-email { text-align: left; }
  .position-item summary { min-height: 66px; padding: 16px 18px; font-size: 17px; }
  .position-detail { padding: 20px 18px 26px; }
  .careers-cta { padding-block: 60px; }
}
</style>
