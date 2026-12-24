<template>
  <div class="news-detail-container">
    <div class="container-fluid">
      <main class="news-main">
        <!-- 新闻标题 -->
        <div class="news-header">
          <h1 class="news-title">{{ isChallengeStart ? '第三届地外车算法挑战赛启动' : '平台新增月表环境模拟模块' }}</h1>
          <div class="news-meta">
            <el-text type="info" size="small">发布时间：{{ isChallengeStart ? '2026-01-05' : '2026-01-10' }}</el-text>
          </div>
        </div>
        
        <!-- 新闻内容 -->
        <div class="news-content">
          <!-- 新闻图片 -->
          <div class="news-image-section">
            <el-image 
              :src="isChallengeStart ? '/onsite/images/moon2.jpeg' : '/onsite/images/moon1.jpg'" 
              fit="cover"
              class="news-image"
              :preview-src-list="[isChallengeStart ? '/onsite/images/moon2.jpeg' : '/onsite/images/moon1.jpg']"
            >
              <template #placeholder>
                <div class="image-placeholder">
                  <el-icon class="image-loading-icon"><Loading /></el-icon>
                  <span>图片加载中...</span>
                </div>
              </template>
            </el-image>
            <div class="image-caption">{{ isChallengeStart ? '地外车算法挑战赛启动仪式' : '月表环境模拟效果图' }}</div>
          </div>
          
          <!-- 新闻正文 -->
          <div class="news-body" v-if="isChallengeStart">
            <p class="news-paragraph">
              第三届地外车控制算法挑战赛正式启动，本次比赛将引入更复杂的任务场景和评估指标，为全球研究者提供一个展示和交流地外车控制算法的平台。
            </p>
            
            <h2 class="news-subtitle">赛事亮点</h2>
            <div class="feature-grid">
              <el-card shadow="hover" class="feature-card">
                <template #header>
                  <div class="feature-header">
                    <el-icon class="feature-icon"><Trophy /></el-icon>
                    <span>全新赛题设计</span>
                  </div>
                </template>
                <div class="feature-content">
                  <p>引入更复杂的地外环境场景，包括多种地形组合和动态环境因素。</p>
                </div>
              </el-card>
              
              <el-card shadow="hover" class="feature-card">
                <template #header>
                  <div class="feature-header">
                    <el-icon class="feature-icon"><DataAnalysis /></el-icon>
                    <span>多维度评估体系</span>
                  </div>
                </template>
                <div class="feature-content">
                  <p>从感知、规划、控制等多个维度全面评估算法性能。</p>
                </div>
              </el-card>
              
              <el-card shadow="hover" class="feature-card">
                <template #header>
                  <div class="feature-header">
                    <el-icon class="feature-icon"><User /></el-icon>
                    <span>全球参与</span>
                  </div>
                </template>
                <div class="feature-content">
                  <p>欢迎全球高校、研究机构和企业组队参与，促进国际交流与合作。</p>
                </div>
              </el-card>
            </div>
            
            <h2 class="news-subtitle">比赛规则</h2>
            <ul class="advantage-list">
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>比赛分为感知、规划、综合三个类型</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>难度分为A、B、C三个级别</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>参赛队伍需在截止日期前提交算法</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>平台将自动评测算法性能并生成排名</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>优秀算法将有机会在学术会议上展示</span>
              </li>
            </ul>
            
            <h2 class="news-subtitle">参赛流程</h2>
            <p class="news-paragraph">
              参赛队伍可以通过以下步骤参与比赛：
            </p>
            <ol class="usage-steps">
              <li class="step-item">
                <span class="step-number">1</span>
                <div class="step-content">
                  <h4>注册平台账号</h4>
                  <p>访问平台官网，注册团队账号并完善信息</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">2</span>
                <div class="step-content">
                  <h4>选择赛题类型</h4>
                  <p>根据团队专长选择合适的赛题类型和难度级别</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">3</span>
                <div class="step-content">
                  <h4>下载赛题资料</h4>
                  <p>获取赛题详细说明和测试数据</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">4</span>
                <div class="step-content">
                  <h4>开发算法</h4>
                  <p>基于赛题要求开发地外车控制算法</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">5</span>
                <div class="step-content">
                  <h4>提交算法</h4>
                  <p>在截止日期前上传算法并进行测试</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">6</span>
                <div class="step-content">
                  <h4>查看结果</h4>
                  <p>平台自动评测后，查看算法性能和排名</p>
                </div>
              </li>
            </ol>
            
            <h2 class="news-subtitle">时间安排</h2>
            <div class="schedule-list">
              <el-timeline>
                <el-timeline-item timestamp="2026-01-05" placement="top">
                  <el-card shadow="hover" class="schedule-card">
                    <div class="schedule-content">
                      <h4>比赛启动</h4>
                      <p>发布比赛公告和赛题说明</p>
                    </div>
                  </el-card>
                </el-timeline-item>
                <el-timeline-item timestamp="2026-02-15" placement="top">
                  <el-card shadow="hover" class="schedule-card">
                    <div class="schedule-content">
                      <h4>报名截止</h4>
                      <p>参赛队伍注册和报名截止</p>
                    </div>
                  </el-card>
                </el-timeline-item>
                <el-timeline-item timestamp="2026-03-31" placement="top">
                  <el-card shadow="hover" class="schedule-card">
                    <div class="schedule-content">
                      <h4>算法提交截止</h4>
                      <p>参赛队伍提交算法的最后期限</p>
                    </div>
                  </el-card>
                </el-timeline-item>
                <el-timeline-item timestamp="2026-04-15" placement="top">
                  <el-card shadow="hover" class="schedule-card">
                    <div class="schedule-content">
                      <h4>结果公布</h4>
                      <p>公布比赛结果和排名</p>
                    </div>
                  </el-card>
                </el-timeline-item>
              </el-timeline>
            </div>
            
            <h2 class="news-subtitle">联系方式</h2>
            <p class="news-paragraph">
              如有任何关于比赛的问题，请通过以下方式联系组委会：
            </p>
            <ul class="contact-list">
              <li class="contact-item">
                <el-icon class="contact-icon"><Phone /></el-icon>
                <span>电话：123-4567-8910</span>
              </li>
              <li class="contact-item">
                <el-icon class="contact-icon"><Message /></el-icon>
                <span>邮箱：challenge@example.com</span>
              </li>
              <li class="contact-item">
                <el-icon class="contact-icon"><ChatLineSquare /></el-icon>
                <span>QQ群：123456789</span>
              </li>
            </ul>
            
            <div class="news-footer">
              <p class="contact-info">
                期待您的参与，共同推动地外车控制算法的发展！
              </p>
            </div>
          </div>
          
          <!-- 月表环境模拟模块新闻内容 -->
          <div class="news-body" v-else>
            <p class="news-paragraph">
              为了提供更真实的测试环境，平台新增了高精度月表环境模拟模块，支持多种地形和光照条件。这一模块的推出将显著提升地外车控制算法测试的真实性和可靠性。
            </p>
            
            <h2 class="news-subtitle">模块特点</h2>
            <div class="feature-grid">
              <el-card shadow="hover" class="feature-card">
                <template #header>
                  <div class="feature-header">
                    <el-icon class="feature-icon"><View /></el-icon>
                    <span>高精度地形模拟</span>
                  </div>
                </template>
                <div class="feature-content">
                  <p>基于真实月表数据构建的高精度地形模型，包括陨石坑、岩石、土壤等多种地形元素。</p>
                </div>
              </el-card>
              
              <el-card shadow="hover" class="feature-card">
                <template #header>
                  <div class="feature-header">
                    <el-icon class="feature-icon"><Sunny /></el-icon>
                    <span>动态光照系统</span>
                  </div>
                </template>
                <div class="feature-content">
                  <p>支持不同太阳高度角的光照条件，模拟真实的阴影效果和光照变化。</p>
                </div>
              </el-card>
              
              <el-card shadow="hover" class="feature-card">
                <template #header>
                  <div class="feature-header">
                    <el-icon class="feature-icon"><Cloudy /></el-icon>
                    <span>环境参数可调</span>
                  </div>
                </template>
                <div class="feature-content">
                  <p>可调整地形复杂度、光照强度、重力等多种环境参数，适应不同测试场景。</p>
                </div>
              </el-card>
            </div>
            
            <h2 class="news-subtitle">技术优势</h2>
            <ul class="advantage-list">
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>基于真实月表数据，提供高度真实的模拟环境</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>支持多种地形和光照条件的组合测试</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>与现有算法评测系统无缝集成</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>提供详细的环境参数配置界面</span>
              </li>
              <li class="advantage-item">
                <el-icon class="advantage-icon"><Check /></el-icon>
                <span>支持批量测试和自动化评测</span>
              </li>
            </ul>
            
            <h2 class="news-subtitle">使用方法</h2>
            <p class="news-paragraph">
              用户可以通过以下步骤使用月表环境模拟模块：
            </p>
            <ol class="usage-steps">
              <li class="step-item">
                <span class="step-number">1</span>
                <div class="step-content">
                  <h4>进入模拟环境配置页面</h4>
                  <p>在赛题详情页面点击"模拟环境配置"按钮</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">2</span>
                <div class="step-content">
                  <h4>选择地形类型</h4>
                  <p>从预设的地形模板中选择或自定义地形参数</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">3</span>
                <div class="step-content">
                  <h4>调整环境参数</h4>
                  <p>设置光照条件、重力、摩擦力等环境参数</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">4</span>
                <div class="step-content">
                  <h4>开始测试</h4>
                  <p>上传算法并开始在模拟环境中测试</p>
                </div>
              </li>
              <li class="step-item">
                <span class="step-number">5</span>
                <div class="step-content">
                  <h4>查看评测结果</h4>
                  <p>获取详细的算法性能评测报告</p>
                </div>
              </li>
            </ol>
            
            <h2 class="news-subtitle">应用场景</h2>
            <p class="news-paragraph">
              月表环境模拟模块适用于以下场景：
            </p>
            <div class="scenario-list">
              <el-tag type="info" class="scenario-tag">地外车导航算法测试</el-tag>
              <el-tag type="info" class="scenario-tag">避障算法性能评估</el-tag>
              <el-tag type="info" class="scenario-tag">路径规划算法验证</el-tag>
              <el-tag type="info" class="scenario-tag">环境感知算法测试</el-tag>
              <el-tag type="info" class="scenario-tag">控制系统鲁棒性评估</el-tag>
            </div>
            
            <h2 class="news-subtitle">未来规划</h2>
            <p class="news-paragraph">
              平台团队计划在未来几个月内继续增强月表环境模拟模块的功能，包括：
            </p>
            <ul class="future-plans">
              <li class="plan-item">
                <el-icon class="plan-icon"><Right /></el-icon>
                <span>添加火星表面环境模拟</span>
              </li>
              <li class="plan-item">
                <el-icon class="plan-icon"><Right /></el-icon>
                <span>支持动态天气变化模拟</span>
              </li>
              <li class="plan-item">
                <el-icon class="plan-icon"><Right /></el-icon>
                <span>提供更详细的地形编辑工具</span>
              </li>
              <li class="plan-item">
                <el-icon class="plan-icon"><Right /></el-icon>
                <span>集成机器学习模型进行环境预测</span>
              </li>
            </ul>
            
            <div class="news-footer">
              <p class="contact-info">
                如有任何问题或建议，请联系平台技术支持：<a href="mailto:support@example.com">support@example.com</a>
              </p>
            </div>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { 
  View, Sunny, Cloudy, Check, Right, Loading, Trophy, DataAnalysis, User, Phone, Message, ChatLineSquare
} from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()

const isChallengeStart = computed(() => {
  return route.path === '/news/challenge-start'
})

onMounted(() => {
  // 页面加载时的初始化操作
  console.log('News detail page loaded')
})
</script>

<style scoped>
/* 主容器样式 */
.news-detail-container {
  padding: 20px;
  background: linear-gradient(135deg, #f0f7ff 0%, #ffffff 100%);
  min-height: 100vh;
  color: #2c3e50;
}

.container-fluid {
  width: 100%;
  max-width: 100%;
  padding: 0;
  margin: 0;
  min-width: 1200px;
}

/* 主内容区域 */
.news-main {
  padding: 40px 30px;
  position: relative;
  z-index: 1;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
  min-width: 1200px;
  box-sizing: border-box;
}

/* 新闻标题区域 */
.news-header {
  background: rgba(255, 255, 255, 0.98);
  padding: 40px;
  border-radius: 12px;
  margin-bottom: 30px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(22, 93, 255, 0.1);
  text-align: center;
}

.news-title {
  color: #165dff;
  font-size: 36px;
  font-weight: 700;
  margin-bottom: 20px;
  line-height: 1.4;
}

.news-meta {
  display: flex;
  justify-content: center;
  gap: 30px;
  margin-top: 20px;
}

/* 新闻内容区域 */
.news-content {
  background: rgba(255, 255, 255, 0.98);
  padding: 40px;
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(22, 93, 255, 0.1);
}

/* 新闻图片 */
.news-image-section {
  margin-bottom: 40px;
  text-align: center;
}

.news-image {
  width: 100%;
  height: 400px;
  object-fit: cover;
  border-radius: 8px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
  transition: all 0.3s ease;
}

.news-image:hover {
  transform: scale(1.02);
  box-shadow: 0 8px 24px rgba(66, 153, 225, 0.4);
}

.image-caption {
  margin-top: 10px;
  color: #64748b;
  font-size: 14px;
  font-style: italic;
}

.image-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 400px;
  background: rgba(66, 153, 225, 0.1);
  border-radius: 8px;
  color: #a0aec0;
}

.image-loading-icon {
  font-size: 48px;
  margin-bottom: 10px;
  color: #4299e1;
  animation: spin 2s linear infinite;
}

@keyframes spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* 新闻正文 */
.news-body {
  line-height: 1.8;
}

.news-paragraph {
  font-size: 16px;
  color: #2c3e50;
  margin-bottom: 25px;
  text-align: justify;
}

.news-subtitle {
  color: #165dff;
  font-size: 24px;
  font-weight: 600;
  margin: 40px 0 20px;
  padding-bottom: 10px;
  border-bottom: 2px solid rgba(22, 93, 255, 0.2);
}

/* 特点网格 */
.feature-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
  margin: 30px 0;
}

.feature-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.feature-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 12px 40px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.3);
}

.feature-header {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 15px 20px;
  border-bottom: 1px solid rgba(22, 93, 255, 0.1);
}

.feature-icon {
  font-size: 20px;
  color: #165dff;
}

.feature-header span {
  color: #165dff;
  font-weight: 600;
  font-size: 16px;
}

.feature-content {
  padding: 20px;
}

.feature-content p {
  color: #64748b;
  line-height: 1.6;
  margin: 0;
}

/* 优势列表 */
.advantage-list {
  list-style: none;
  padding: 0;
  margin: 20px 0;
}

.advantage-item {
  display: flex;
  align-items: flex-start;
  gap: 15px;
  padding: 15px 0;
  border-bottom: 1px solid rgba(22, 93, 255, 0.1);
}

.advantage-icon {
  font-size: 18px;
  color: #10b981;
  margin-top: 2px;
  flex-shrink: 0;
}

.advantage-item span {
  color: #2c3e50;
  font-size: 16px;
  line-height: 1.6;
}

/* 使用步骤 */
.usage-steps {
  list-style: none;
  padding: 0;
  margin: 20px 0;
}

.step-item {
  display: flex;
  gap: 20px;
  margin-bottom: 30px;
  align-items: flex-start;
}

.step-number {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  color: white;
  border-radius: 50%;
  font-weight: 700;
  font-size: 18px;
  flex-shrink: 0;
}

.step-content {
  flex: 1;
}

.step-content h4 {
  color: #165dff;
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 10px;
}

.step-content p {
  color: #64748b;
  line-height: 1.6;
  margin: 0;
}

/* 应用场景 */
.scenario-list {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin: 20px 0;
}

.scenario-tag {
  font-size: 14px;
  padding: 8px 16px;
  border-radius: 20px;
}

/* 未来规划 */
.future-plans {
  list-style: none;
  padding: 0;
  margin: 20px 0;
}

.plan-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 0;
  border-bottom: 1px solid rgba(22, 93, 255, 0.1);
}

.plan-icon {
  font-size: 16px;
  color: #165dff;
  flex-shrink: 0;
}

.plan-item span {
  color: #2c3e50;
  font-size: 16px;
  line-height: 1.6;
}

/* 新闻页脚 */
.news-footer {
  margin-top: 50px;
  padding-top: 30px;
  border-top: 2px solid rgba(22, 93, 255, 0.2);
  text-align: center;
}

.contact-info {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.contact-info a {
  color: #165dff;
  text-decoration: none;
  font-weight: 500;
}

.contact-info a:hover {
  text-decoration: underline;
}

/* 日程安排 */
.schedule-list {
  margin: 20px 0;
}

.schedule-card {
  margin-bottom: 20px;
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 8px;
}

.schedule-content h4 {
  color: #165dff;
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 5px;
}

.schedule-content p {
  color: #64748b;
  margin: 0;
  font-size: 14px;
}

/* 联系方式 */
.contact-list {
  list-style: none;
  padding: 0;
  margin: 20px 0;
}

.contact-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 10px 0;
  border-bottom: 1px solid rgba(22, 93, 255, 0.1);
}

.contact-icon {
  font-size: 18px;
  color: #165dff;
  flex-shrink: 0;
}

.contact-item span {
  color: #2c3e50;
  font-size: 16px;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .news-detail-container,
  .container-fluid,
  .news-main {
    min-width: 1200px;
  }
}
</style>