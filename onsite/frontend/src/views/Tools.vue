<template>
  <div class="tools-page">
    <div class="background-overlay"></div>
    <div class="container-fluid">
      <main class="tech-main">
        <!-- 页面标题 -->
        <div class="page-header">
          <h2 class="tech-title">工具中心</h2>
          <p class="page-subtitle">探索和使用我们提供的地外车控制算法测试工具</p>
        </div>
        
        <!-- 工具分类 -->
        <div class="tool-categories">
          <div class="tools-grid">
            <el-card class="tool-card" shadow="hover" v-for="tool in allTools" :key="tool.id">
              <template #header>
                <div class="card-header">
                  <el-icon class="card-icon"><component :is="tool.icon" /></el-icon>
                  <span class="tool-title">{{ tool.title }}</span>
                </div>
              </template>
              <div class="card-content">
                <!-- 工具介绍 -->
                <div class="tool-intro">
                  <h4 class="intro-title">工具介绍</h4>
                  <p class="intro-desc">{{ tool.description }}</p>
                </div>
                
                <!-- 工具特性 -->
                <div class="tool-features">
                  <h4 class="features-title">主要特性</h4>
                  <ul class="features-list">
                    <li v-for="(feature, index) in tool.features" :key="index" class="feature-item">
                      <el-icon class="feature-icon"><Check /></el-icon>
                      {{ feature.feature }}
                    </li>
                  </ul>
                </div>
                
                <!-- 演示视频 -->
                <div class="tool-video" v-if="tool.video_url">
                  <h4 class="video-title">演示视频</h4>
                  <div class="video-container">
                    <el-video
                      :src="tool.video_url"
                      :poster="tool.poster_url"
                      controls
                      class="demo-video"
                    ></el-video>
                  </div>
                </div>
                
                <!-- 下载功能 -->
                <div class="tool-download">
                  <h4 class="download-title">下载资源</h4>
                  <div class="download-links">
                    <el-button
                      type="primary"
                      size="small"
                      @click="downloadTool(tool, link)"
                      class="download-button"
                      v-for="(link, index) in tool.download_links"
                      :key="index"
                    >
                      <el-icon class="download-icon"><Download /></el-icon>
                      {{ link.name }} ({{ link.size }})
                    </el-button>
                  </div>
                  
                  <!-- 系统要求 -->
                  <div class="system-requirements" v-if="tool.system_requirements">
                    <h4 class="requirements-title">系统要求</h4>
                    <div class="requirements-content">
                      <div class="requirement-item" v-for="(req, key) in tool.system_requirements" :key="key">
                        <span class="req-key">{{ key }}:</span>
                        <span class="req-value">{{ req }}</span>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            </el-card>
          </div>
        </div>
        
        <!-- 鸣谢单位 -->
        <div class="acknowledgments-section">
          <h3 class="section-title">鸣谢单位</h3>
          <div class="acknowledgments-container">
            <el-card class="acknowledgment-card" shadow="hover" v-for="unit in acknowledgmentUnits" :key="unit.id">
              <div class="acknowledgment-content">
                <div class="unit-logo">
                  <el-icon class="logo-icon"><Cpu /></el-icon>
                </div>
                <div class="unit-info">
                  <h4 class="unit-name">{{ unit.name }}</h4>
                  <p class="unit-desc">{{ unit.description }}</p>
                </div>
              </div>
            </el-card>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useI18nStore } from '../stores/i18n'
import { ElMessage } from 'element-plus'
import { 
  Cpu, Document, Download, Check 
} from '@element-plus/icons-vue'
import { api } from '../stores/index'

const i18nStore = useI18nStore()

// 所有工具数据
const allTools = ref([])

// 鸣谢单位数据
const acknowledgmentUnits = ref([])

// 加载工具数据
const loadTools = async () => {
  try {
    const response = await api.get('tools/list/')
    // 处理图标字段，转换为对应的组件
    const tools = response.data.map(tool => {
      // 根据icon字段返回对应的组件
      let iconComponent = Cpu
      if (tool.icon === 'Document') {
        iconComponent = Document
      }
      return {
        ...tool,
        icon: iconComponent
      }
    })
    allTools.value = tools
  } catch (error) {
    console.error('获取工具列表失败:', error)
    ElMessage.error('获取工具列表失败')
  }
}

// 加载鸣谢单位数据
const loadAcknowledgments = async () => {
  try {
    const response = await api.get('tools/acknowledgments/')
    acknowledgmentUnits.value = response.data
  } catch (error) {
    console.error('获取鸣谢单位列表失败:', error)
    ElMessage.error('获取鸣谢单位列表失败')
  }
}

// 下载工具
const downloadTool = (tool, link) => {
  console.log('开始下载：', tool.title, link.name)
  console.log('下载URL：', link.url)
  
  // 创建下载链接
  const a = document.createElement('a')
  a.href = link.url
  a.download = link.url.split('/').pop() // 获取文件名
  a.target = '_blank'
  
  // 触发点击
  document.body.appendChild(a)
  a.click()
  document.body.removeChild(a)
  
  ElMessage.success(`开始下载：${link.name}`)
}

// 页面挂载时加载数据
onMounted(() => {
  loadTools()
  loadAcknowledgments()
})
</script>

<style scoped>
/* 页面容器样式 */
.tools-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f0f7ff 0%, #ffffff 100%);
  color: #2c3e50;
  position: relative;
  overflow: visible;
  min-width: 1200px;
}

/* 背景科技效果 */
.background-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 100%;
  background: 
    radial-gradient(circle at 20% 50%, rgba(22, 93, 255, 0.08) 0%, transparent 50%),
    radial-gradient(circle at 80% 50%, rgba(22, 93, 255, 0.08) 0%, transparent 50%);
  z-index: 0;
  pointer-events: none;
}

/* 主内容区域 */
.tech-main {
  padding: 40px 30px;
  position: relative;
  z-index: 1;
  max-width: 1400px;
  margin: 0 auto;
  width: 100%;
  min-width: 1200px;
  box-sizing: border-box;
}

/* 页面标题 */
.page-header {
  background: rgba(255, 255, 255, 0.98);
  padding: 50px;
  border-radius: 12px;
  margin-bottom: 40px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(22, 93, 255, 0.1);
  text-align: center;
  width: 100%;
  min-width: 1140px;
  box-sizing: border-box;
}

.tech-title {
  margin-top: 0;
  color: #165dff;
  font-size: 28px;
  font-weight: 700;
  margin-bottom: 10px;
  letter-spacing: 1px;
}

.page-subtitle {
  color: #64748b;
  font-size: 16px;
  margin-bottom: 20px;
  font-weight: 500;
}

/* 工具分类标签页 */
.tool-tabs {
  margin-bottom: 30px;
  width: 100%;
  min-width: 1140px;
}

:deep(.el-tabs__header) {
  margin-bottom: 30px;
}

:deep(.el-tabs__nav) {
  background: rgba(255, 255, 255, 0.98);
  padding: 10px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(22, 93, 255, 0.1);
}

:deep(.el-tabs__item) {
  color: #64748b;
  font-weight: 500;
  padding: 8px 20px;
  border-radius: 6px;
  transition: all 0.3s ease;
}

:deep(.el-tabs__item.is-active) {
  color: #165dff;
  background: rgba(22, 93, 255, 0.1);
}

:deep(.el-tabs__item:hover) {
  color: #165dff;
}

:deep(.el-tabs__active-bar) {
  background-color: #165dff;
}

/* 工具网格布局 */
.tools-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(500px, 1fr));
  gap: 30px;
  width: 100%;
  min-width: 1140px;
}

/* 工具卡片样式 */
.tool-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  width: 100%;
  min-width: 500px;
}

.tool-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.2);
}

/* 卡片头部 */
.card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 15px 20px;
  border-bottom: 1px solid rgba(66, 153, 225, 0.2);
}

.card-icon {
  font-size: 18px;
  color: #4299e1;
}

.card-header span {
  color: #2c3e50;
  font-weight: 600;
  font-size: 16px;
}

/* 卡片内容 */
.card-content {
  padding: 20px;
}

/* 工具介绍 */
.tool-intro {
  margin-bottom: 25px;
}

.intro-title {
  color: #165dff;
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.intro-desc {
  color: #64748b;
  line-height: 1.6;
  font-size: 14px;
}

/* 工具特性 */
.tool-features {
  margin-bottom: 25px;
}

.features-title {
  color: #165dff;
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 15px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.features-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.feature-item {
  color: #64748b;
  font-size: 14px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.feature-icon {
  color: #4299e1;
  font-size: 14px;
}

/* 演示视频 */
.tool-video {
  margin-bottom: 25px;
}

.video-title {
  color: #165dff;
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 15px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.video-container {
  width: 100%;
  border-radius: 8px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(22, 93, 255, 0.1);
}

.demo-video {
  width: 100%;
  height: 250px;
  object-fit: cover;
}

/* 下载功能 */
.tool-download {
  margin-bottom: 20px;
}

.download-title {
  color: #165dff;
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 15px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.download-links {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
}

.download-button {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  border: none;
  border-radius: 6px;
  font-weight: 600;
  transition: all 0.3s ease;
  min-width: 120px;
  justify-content: flex-start;
  gap: 8px;
}

.download-button:hover {
  background: linear-gradient(135deg, #0f3460 0%, #165dff 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.4);
}

.download-icon {
  font-size: 14px;
}

/* 系统要求 */
.system-requirements {
  background: rgba(22, 93, 255, 0.05);
  padding: 15px;
  border-radius: 8px;
  border: 1px solid rgba(22, 93, 255, 0.1);
}

.requirements-title {
  color: #165dff;
  font-size: 14px;
  font-weight: 600;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.requirements-content {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.requirement-item {
  display: flex;
  gap: 10px;
  font-size: 13px;
  color: #64748b;
}

.req-key {
  font-weight: 500;
  color: #2c3e50;
  min-width: 80px;
}

.req-value {
  flex: 1;
}

/* 鸣谢单位样式 */
.acknowledgments-section {
  margin-top: 40px;
  width: 100%;
  min-width: 1140px;
}

.acknowledgments-container {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 20px;
  width: 100%;
}

.acknowledgment-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  width: 100%;
  min-width: 350px;
}

.acknowledgment-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.2);
}

.acknowledgment-content {
  display: flex;
  align-items: center;
  gap: 20px;
  padding: 20px;
}

.unit-logo {
  width: 60px;
  height: 60px;
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.logo-icon {
  font-size: 32px;
  color: #ffffff;
}

.unit-info {
  flex: 1;
}

.unit-name {
  color: #165dff;
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 8px;
}

.unit-desc {
  color: #64748b;
  font-size: 14px;
  line-height: 1.5;
  margin: 0;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .tech-main,
  .page-header,
  .tool-tabs,
  .tools-grid,
  .tool-card,
  .acknowledgments-section,
  .acknowledgments-container,
  .acknowledgment-card {
    min-width: 1200px;
  }
  
  .tools-grid,
  .acknowledgments-container {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>