<script setup>
import { nextTick, onBeforeUnmount, ref } from "vue";
import { releaseVideo, useVideoLifecycle } from "../composables/useVideoLifecycle";
const dialog = ref(null);
const selected = ref(null);
const video = ref(null);
useVideoLifecycle(video);
let trigger = null;
async function open(item, source) {
  trigger = source;
  selected.value = item;
  await nextTick();
  dialog.value.showModal();
  document.body.classList.add("dialog-open");
  video.value?.play().catch(() => undefined);
}
function closed() {
  releaseVideo(video.value);
  selected.value = null;
  document.body.classList.remove("dialog-open");
  trigger?.focus({ preventScroll: true });
}
function close() {
  releaseVideo(video.value);
  dialog.value?.close();
}
onBeforeUnmount(() => { video.value?.pause(); document.body.classList.remove("dialog-open"); });
defineExpose({ open });
</script>
<template>
  <dialog ref="dialog" class="case-dialog" aria-labelledby="case-dialog-title" @click.self="close" @cancel.prevent="close" @close="closed">
    <div v-if="selected" class="dialog-panel">
      <header><div><span>{{ selected.type }}</span><h3 id="case-dialog-title">{{ selected.title }}</h3></div><button type="button" aria-label="关闭视频" @click="close">×</button></header>
      <video ref="video" :src="selected.video" :poster="selected.poster" controls playsinline preload="none"></video>
      <dl class="dialog-facts"><div><dt>对象</dt><dd>{{ selected.object }}</dd></div><div><dt>演示目标</dt><dd>{{ selected.target }}</dd></div><div><dt>仿真类型</dt><dd>{{ selected.type }}</dd></div></dl>
    </div>
  </dialog>
</template>
<style scoped>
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


.dialog-facts { display:grid; margin:0; }
.dialog-facts div { display:grid; gap:6px; }
.dialog-facts dt { color:#8fa9c2; font-size:11px; }
.dialog-facts dd { margin:0; font-size:12px; line-height:1.7; }
@media(max-width:680px) { .dialog-facts { grid-template-columns:1fr; } .dialog-panel header h3 { font-size:17px; } }
</style>
