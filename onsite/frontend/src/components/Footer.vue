<template>
  <!-- 页脚 -->
  <footer class="tech-footer">
    <div class="footer-content">
      <div class="footer-left">
        <div class="footer-logo">
          <el-icon class="footer-logo-icon"><Cpu /></el-icon>
          <span>地外车控制算法测试平台</span>
        </div>
        <p class="footer-copyright">© 2026 地外车控制算法测试平台. All rights reserved.</p>
      </div>
      
      <div class="footer-links">
        <el-link :underline="false" class="footer-link" @click="navigateToAbout">关于我们</el-link>
        <el-link :underline="false" class="footer-link" @click="contactUs">联系我们</el-link>
      </div>
    </div>
    
    <!-- 备案信息 -->
    <div class="record-info-center">
      <div class="record-info">
        <el-icon class="record-icon"><Document /></el-icon>
        <span class="record-number">京ICP备2026000000号</span>
      </div>
      <div class="record-info">
        <el-icon class="record-icon"><DocumentChecked /></el-icon>
        <span class="record-number">京公网安备11010802030000号</span>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { Cpu, Document, DocumentChecked } from '@element-plus/icons-vue'
import { useRouter } from 'vue-router'

const router = useRouter()

const navigateToAbout = () => {
  router.push('/about')
}

const contactUs = () => {
  window.location.href = 'mailto:zhangsumin@jlu.edu.cn'
}
</script>

<style scoped>
/* 页脚样式 */
.tech-footer {
  background: rgba(255, 255, 255, 0.98);
  border-top: 1px solid rgba(22, 93, 255, 0.1);
  padding: 40px 30px;
  width: 100%;
  min-width: 1200px;
  box-sizing: border-box;
  box-shadow: 0 -2px 12px rgba(0, 0, 0, 0.08);
  position: relative;
  z-index: 10;
  margin-top: auto;
}

.footer-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  max-width: 1400px;
  margin: 0 auto;
  width: 100%;
  min-width: 1140px;
  flex-wrap: wrap;
  gap: 30px;
}

.footer-logo {
  display: flex;
  align-items: center;
  gap: 15px;
  margin-bottom: 15px;
}

.footer-logo-icon {
  font-size: 32px;
  color: #165dff;
}

.footer-logo span {
  color: #2c3e50;
  font-size: 20px;
  font-weight: 600;
}

.footer-copyright {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.record-info {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #64748b;
  font-size: 14px;
}

.record-icon {
  font-size: 16px;
  color: #165dff;
}

.record-number {
  font-weight: 500;
}

.footer-links {
  display: flex;
  gap: 30px;
}

.footer-link {
  color: #64748b;
  font-size: 16px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.footer-link:hover {
  color: #165dff;
  transform: translateY(-2px);
}

.record-info-center {
  display: flex;
  justify-content: center;
  align-items: center;
  margin-top: 20px;
  width: 100%;
  gap: 30px;
  flex-wrap: wrap;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .tech-footer,
  .footer-content {
    min-width: 1200px;
  }
}
</style>