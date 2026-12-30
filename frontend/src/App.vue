<script setup>
import { computed, onMounted, ref } from "vue";

import ApplicationsSection from "./components/ApplicationsSection.vue";
import CapabilitiesSection from "./components/CapabilitiesSection.vue";
import CasesPage from "./components/CasesPage.vue";
import CareersPage from "./components/CareersPage.vue";
import ContactFooter from "./components/ContactFooter.vue";
import DemoSection from "./components/DemoSection.vue";
import HeroCarousel from "./components/HeroCarousel.vue";
import SiteConfigState from "./components/SiteConfigState.vue";
import SiteHeader from "./components/SiteHeader.vue";
import TechnologySection from "./components/TechnologySection.vue";
import WorkflowSection from "./components/WorkflowSection.vue";


const siteConfig = ref(null);
const siteHeader = ref(null);
const configState = ref("loading");
const configError = ref("");
const isCareersPage = /^\/careers\/?$/.test(window.location.pathname);
const isCasesPage = /^\/cases\/?$/.test(window.location.pathname);
const isInnerPage = isCareersPage || isCasesPage;
const navigation = computed(() => (siteConfig.value?.navigation ?? []).map((item) => ({
  ...item,
  href: isInnerPage && item.href.startsWith("#") ? `/${item.href}` : item.href,
  active: item.label === (isCareersPage ? "加入我们" : isCasesPage ? "案例演示" : "首页"),
})));

const headerNavigation = computed(() => navigation.value.filter(
  (item) => !["EchoSim", "应用场景", "技术支持", "关于我们"].includes(item.label),
));

function isValidSiteConfig(value) {
  return Boolean(
    value?.brand?.name &&
      value?.brand?.company &&
      Array.isArray(value?.navigation) &&
      value.navigation.length > 0 &&
      value?.contact?.email &&
      value?.contact?.phone,
  );
}

async function loadSiteConfig() {
  configState.value = "loading";
  configError.value = "";

  try {
    const response = await fetch("/api/site-config/");
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    const data = await response.json();
    if (!isValidSiteConfig(data)) throw new Error("Invalid site configuration");

    siteConfig.value = data;
    configState.value = "ready";
  } catch (error) {
    console.error("Unable to load site configuration.", error);
    siteConfig.value = null;
    configError.value = "网站内容暂时无法加载，请稍后重试。";
    configState.value = "error";
  }
}

onMounted(() => {
  if (isCasesPage) {
    document.title = "更多演示案例 | EchoSim 车辆仿真平台";
    document.querySelector('meta[name="description"]')?.setAttribute("content", "浏览车辆动力学、道路与场景仿真、结构与接触分析、EchoAgent 工程演示及 41 个 EchoMBDS-View / FreeCAD 操作录屏和运动回放实例。");
  }
  if (isCareersPage) {
    document.title = "加入我们 | EchoSim 车辆仿真平台";
    document.querySelector('meta[name="description"]')?.setAttribute("content", "查看吉林省睿语智软科技有限公司的招聘岗位与岗位要求，加入 EchoSim 团队。");
  }
  loadSiteConfig();
});
</script>

<template>
  <SiteConfigState
    v-if="configState !== 'ready'"
    :state="configState"
    :message="configError"
    @retry="loadSiteConfig"
  />

  <div v-else id="top" class="site-shell">
    <SiteHeader
      ref="siteHeader"
      :brand="siteConfig.brand"
      :contact="siteConfig.contact"
      :navigation="headerNavigation"
      :home-href="isInnerPage ? '/' : '#top'"
    />

    <CasesPage v-if="isCasesPage" />
    <main v-else-if="!isCareersPage" class="page-stage">
      <HeroCarousel @contact="siteHeader?.openContactDialog()" />
      <WorkflowSection />
      <CapabilitiesSection />
      <ApplicationsSection />
      <DemoSection />
      <TechnologySection />
    </main>
    <CareersPage v-else :email="siteConfig.contact.email" />

    <ContactFooter
      :brand="siteConfig.brand"
      :contact="siteConfig.contact"
      :navigation="navigation"
      :show-contact-cta="!isCareersPage"
    />
  </div>
</template>

