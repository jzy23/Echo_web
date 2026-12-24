<template>
  <div id="app">
    <Header />
    <main class="app-main">
      <router-view></router-view>
    </main>
    <Footer />
  </div>
</template>

<script setup>
import Header from './components/Header.vue'
import Footer from './components/Footer.vue'
</script>

<style>
/* 全局样式重置 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #2c3e50;
  overflow-x: auto;
  background: linear-gradient(135deg, #f0f7ff 0%, #ffffff 100%);
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

#app {
  width: 100%;
  min-width: 1200px;
  flex: 1;
  display: flex;
  flex-direction: column;
}

/* 主内容区域 */
.app-main {
  padding-top: 60px;
  width: 100%;
  min-width: 1200px;
  flex: 1;
}
</style>