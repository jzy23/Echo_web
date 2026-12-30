<script setup>
import { computed, nextTick, onMounted, ref, watch } from "vue";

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
import { useSiteNavigation } from "./composables/useSiteNavigation";


const siteConfig = ref(null);
const siteHeader = ref(null);
const configState = ref("loading");
const configError = ref("");
const { page, handleClick, scrollToInitialAnchor } = useSiteNavigation();
const isCareersPage = computed(() => page.value === "careers");
const isCasesPage = computed(() => page.value === "cases");
const isInnerPage = computed(() => page.value !== "home");
const navigation = computed(() => (siteConfig.value?.navigation ?? []).map((item) => ({
  ...item,
  href: isInnerPage.value && item.href.startsWith("#") ? `/${item.href}` : item.href,
  active: item.label === (isCareersPage.value ? "加入我们" : isCasesPage.value ? "案例演示" : "首页"),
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
    await nextTick();
    scrollToInitialAnchor();
  } catch (error) {
    console.error("Unable to load site configuration.", error);
    siteConfig.value = null;
    configError.value = "网站内容暂时无法加载，请稍后重试。";
    configState.value = "error";
  }
}

const description = document.querySelector('meta[name="description"]');
const metadata = {
  home: {
    title: document.title,
    description: description?.content,
  },
  cases: {
    title: "更多演示案例 | EchoSim 车辆仿真平台",
    description: "浏览车辆动力学、道路与场景仿真、结构与接触分析、EchoAgent 工程演示及 41 个 EchoMBDS-View / FreeCAD 操作录屏和运动回放实例。",
  },
  careers: {
    title: "加入我们 | EchoSim 车辆仿真平台",
    description: "查看吉林省睿语智软科技有限公司的招聘岗位与岗位要求，加入 EchoSim 团队。",
  },
};

watch(page, (currentPage) => {
  document.title = metadata[currentPage].title;
  if (description) description.content = metadata[currentPage].description;
}, { immediate: true });

onMounted(loadSiteConfig);
</script>

<template>
  <SiteConfigState
    v-if="configState !== 'ready'"
    :state="configState"
    :message="configError"
    @retry="loadSiteConfig"
  />

  <div v-else id="top" class="site-shell" @click="handleClick">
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

