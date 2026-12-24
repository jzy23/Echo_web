<template>
  <header class="tech-header">
    <div class="header-content">
      <div class="logo-section">
        <el-icon class="logo-icon"><Cpu /></el-icon>
        <h1>地外车控制算法测试平台</h1>
      </div>
      <div class="buttons-container">
        <div class="nav-buttons">
          <el-button type="primary" @click="$router.push('/')" plain>
            {{ i18nStore.t('nav.home') }}
          </el-button>
          <el-button type="primary" @click="$router.push('/tools')" plain>
            {{ i18nStore.t('nav.tools') }}
          </el-button>
          <el-button type="primary" @click="$router.push('/challenges')" plain>
            {{ i18nStore.t('nav.competition') }}
          </el-button>
        </div>
        <!-- 语言切换 -->
        <div class="language-switch">
          <el-dropdown @command="handleLanguageChange">
            <el-button type="primary" plain>
              {{ i18nStore.t('nav.language') }}
              <el-icon class="el-icon--right">
                <ArrowDown />
              </el-icon>
            </el-button>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="zh">中文</el-dropdown-item>
                <el-dropdown-item command="en">English</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
        <div class="auth-buttons" v-if="!userStore.user">
          <el-button type="primary" @click="$router.push('/login')" plain>
            {{ i18nStore.t('nav.login') }}
          </el-button>
          <el-button type="primary" @click="$router.push('/register')">
            {{ i18nStore.t('nav.register') }}
          </el-button>
        </div>
        <div class="auth-buttons" v-else>
          <el-button type="primary" @click="$router.push('/profile')" plain>
            {{ i18nStore.t('nav.userCenter') }}
          </el-button>
          <el-button type="primary" @click="logout" plain>
            {{ i18nStore.t('nav.logout') }}
          </el-button>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useUserStore } from '../stores/index'
import { useI18nStore } from '../stores/i18n'
import { ElMessage } from 'element-plus'
import { Cpu, ArrowDown } from '@element-plus/icons-vue'
import { useRoute, useRouter } from 'vue-router'

const userStore = useUserStore()
const i18nStore = useI18nStore()
const route = useRoute()
const router = useRouter()

const activeIndex = computed(() => {
  return route.path
})

const logout = () => {
  userStore.logout()
  ElMessage.success(i18nStore.t('msg.logoutSuccess'))
  router.push('/')
}

// 处理语言切换
const handleLanguageChange = (lang) => {
  i18nStore.setLanguage(lang)
  ElMessage.success(`${i18nStore.t('msg.languageChanged')}${i18nStore.t('nav.language')}`)
}
</script>

<style scoped>
/* 头部样式 */
.tech-header {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  z-index: 100;
  width: 100%;
  min-width: 1200px;
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 30px;
  height: 60px;
  max-width: 1400px;
  margin: 0 auto;
  width: 100%;
  min-width: 1200px;
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 15px;
}

.logo-icon {
  font-size: 28px;
  color: #ffffff;
}

.header-content h1 {
  margin: 0;
  color: #ffffff;
  font-size: 20px;
  font-weight: 600;
  letter-spacing: 0.5px;
}

/* 按钮容器 */
.buttons-container {
  display: flex;
  gap: 10px;
  align-items: center;
  margin-left: auto;
}

/* 导航按钮和登录注册按钮 */
.nav-buttons,
.auth-buttons {
  display: flex;
  gap: 10px;
  align-items: center;
}

.nav-buttons .el-button,
.auth-buttons .el-button {
  border-radius: 6px;
  font-weight: 500;
  transition: all 0.3s ease;
  padding: 8px 20px;
  font-size: 14px;
}

.nav-buttons .el-button--primary,
.auth-buttons .el-button--primary {
  background: transparent;
  border-color: #ffffff;
  color: #ffffff;
}

.nav-buttons .el-button--primary:hover,
.auth-buttons .el-button--primary:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: #ffffff;
  color: #ffffff;
}

.nav-buttons .el-button--primary:not(.is-plain),
.auth-buttons .el-button--primary:not(.is-plain) {
  background: rgba(255, 255, 255, 0.2);
  border-color: #ffffff;
}

.nav-buttons .el-button--primary:not(.is-plain):hover,
.auth-buttons .el-button--primary:not(.is-plain):hover {
  background: rgba(255, 255, 255, 0.3);
}
</style>