<template>
  <div class="register-container">
    <el-card class="register-card">
      <template #header>
        <div class="card-header">
          <span>注册功能暂停</span>
        </div>
      </template>
      
      <div class="disabled-content">
        <el-alert 
          title="比赛期间注册功能暂停" 
          type="warning" 
          :closable="false"
          show-icon
        >
          <p>尊敬的用户，感谢您的关注！</p>
          <p>比赛期间本平台注册功能已暂时关闭。</p>
          <p>请前往 <a href="https://www.onsite.com.cn" target="_blank" class="onsite-link">OnSite 主站</a> 进行注册报名。</p>
        </el-alert>
        
        <div class="action-buttons">
          <el-button type="primary" @click="goToLogin">返回登录</el-button>
          <el-button type="default" @click="openOnSite">前往 OnSite 主站</el-button>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'

const router = useRouter()

const goToLogin = () => {
  router.push('/login')
}

const openOnSite = () => {
  window.open('https://www.onsite.com.cn', '_blank')
}
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: #ffffff;
  padding: 20px;
  min-width: 1200px;
}

.register-card {
  width: 600px;
  background: #ffffff !important;
  border: 1px solid #e4e7ed !important;
  border-radius: 12px !important;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1) !important;
  color: #000000 !important;
}

.card-header {
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 24px;
  font-weight: 700;
  color: #000000 !important;
  padding: 20px 0;
  border-bottom: 1px solid #e4e7ed !important;
}

.disabled-content {
  padding: 40px 30px;
}

:deep(.el-alert) {
  margin-bottom: 30px;
  background: rgba(250, 240, 201, 0.3) !important;
  border-color: #e6a23c !important;
}

:deep(.el-alert__description) {
  color: #666666 !important;
  font-size: 16px;
  line-height: 1.8;
}

.onsite-link {
  color: #165dff;
  text-decoration: underline;
  font-weight: 500;
}

.onsite-link:hover {
  color: #0f3460;
}

.action-buttons {
  display: flex;
  justify-content: center;
  gap: 20px;
}

.el-button {
  border-radius: 6px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
  padding: 12px 32px !important;
}

.el-button--primary {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%) !important;
  border: none !important;
  color: #ffffff !important;
}

.el-button--primary:hover {
  background: linear-gradient(135deg, #0f3460 0%, #165dff 100%) !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.4) !important;
  color: #ffffff !important;
}

.el-button--default {
  background: #ffffff !important;
  border: 1px solid #dcdfe6 !important;
  color: #000000 !important;
}

.el-button--default:hover {
  background: rgba(22, 93, 255, 0.1) !important;
  border-color: #165dff !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.3) !important;
  color: #165dff !important;
}
</style>
