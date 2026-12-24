<template>
  <div class="challenges-container">
    <div class="container-fluid">
      <div class="profile-header">
        <h2>赛题中心</h2>
      </div>
      <div class="profile-content">
        <aside class="profile-sidebar" v-if="userStore.user">
          <el-menu
            :default-active="activeMenu"
            class="profile-menu"
            @select="handleMenuSelect"
          >
            <el-menu-item index="challenges">
              <template #icon>
                <el-icon><Document /></el-icon>
              </template>
              <span>赛题列表</span>
            </el-menu-item>
            <el-menu-item index="comments" v-if="userStore.user?.role === 'admin' || userStore.user?.is_superuser">
              <template #icon>
                <el-icon><ChatDotRound /></el-icon>
              </template>
              <span>留言管理</span>
            </el-menu-item>
          </el-menu>
        </aside>
        <main class="profile-main" :class="{ 'full-width': !userStore.user }">
          <!-- 赛事介绍 -->
          <el-card shadow="hover" class="info-card">
            <template #header>
              <div class="card-header">
                <span>赛事介绍</span>
              </div>
            </template>
            <div class="event-intro">
              <div class="intro-content">
                <h3>地外车控制算法挑战赛</h3>
                <p>地外车控制算法挑战赛是一项面向全球开发者的算法竞赛，旨在推动地外车控制技术的发展和创新。比赛提供真实的月表环境模拟，参赛选手可以提交自己的控制算法，测试其在复杂地形下的性能。</p>
                <p>通过比赛，我们希望能够发现和培养优秀的算法人才，促进地外车技术的进步，为未来的地外探测任务做出贡献。</p>
              </div>
            </div>
          </el-card>
          
          <!-- 赛事规则 -->
          <el-card shadow="hover" class="info-card">
            <template #header>
              <div class="card-header">
                <span>赛事规则</span>
              </div>
            </template>
            <div class="event-rules">
              <el-accordion v-model="activeRule" class="rules-accordion">
                <el-accordion-item title="参赛资格" name="1">
                  <p>1. 全球范围内的开发者、研究人员和学生均可参赛</p>
                  <p>2. 可以以个人或团队形式参赛，团队人数不超过5人</p>
                  <p>3. 参赛选手需注册平台账号，并同意比赛条款</p>
                </el-accordion-item>
                <el-accordion-item title="赛题类型" name="2">
                  <p>1. 感知评测：测试地外车环境感知算法的性能</p>
                  <p>2. 规控评测：测试地外车规划与控制算法的性能</p>
                  <p>3. 综合评测：综合考量地外车的各项能力</p>
                </el-accordion-item>
                <el-accordion-item title="提交规则" name="3">
                  <p>1. 参赛选手需按照指定格式提交算法代码</p>
                  <p>2. 每个赛题可以提交多次，以最后一次提交为准</p>
                  <p>3. 提交截止时间后，将无法再提交或修改代码</p>
                </el-accordion-item>
                <el-accordion-item title="评分标准" name="4">
                  <p>1. 完成任务的成功率</p>
                  <p>2. 算法的运行时间和资源消耗</p>
                  <p>3. 算法的鲁棒性和适应性</p>
                  <p>4. 代码的可读性和可维护性</p>
                </el-accordion-item>
                <el-accordion-item title="奖项设置" name="5">
                  <p>1. 每个赛题设一等奖1名</p>
                  <p>2. 每个赛题设二等奖2名</p>
                  <p>3. 每个赛题设三等奖3名</p>
                  <p>4. 所有获奖选手将获得荣誉证书</p>
                </el-accordion-item>
              </el-accordion>
            </div>
          </el-card>
          
          <!-- 赛题标签页 -->
          <el-card shadow="hover" class="challenges-tabs-card">
            <template #header>
              <div class="card-header">
                <span>赛题中心</span>
              </div>
            </template>
            <el-tabs v-model="activeTab" type="card" class="challenges-tabs">
              <!-- 当前赛题 -->
              <el-tab-pane label="当前赛题" name="current">
                <div class="challenges-grid">
                  <el-card class="challenge-card" shadow="hover" v-for="challenge in currentChallenges" :key="challenge.id">
                    <template #header>
                      <div class="challenge-card-header">
                        <div class="challenge-title-block">
                          <span class="challenge-id">赛题ID：{{ challenge.id }}</span>
                          <div class="challenge-title-block">
                          <span class="challenge-id">赛题ID：{{ challenge.id }}</span>
                          <span class="challenge-title">{{ challenge.title }}</span>
                        </div>
                        </div>
                        <div class="challenge-tags">
                          <el-tag size="small" type="info" class="type-tag">
                            {{ challenge.type === 'perception' ? '感知' : challenge.type === 'planning' ? '规控' : '综合' }}
                          </el-tag>
                          <el-tag size="small" :type="getDifficultyType(challenge.difficulty)" class="difficulty-tag">
                            {{ challenge.difficulty }}卷
                          </el-tag>
                        </div>
                      </div>
                    </template>
                    <div class="challenge-card-content">
                      <p class="challenge-desc">{{ challenge.description.substring(0, 150) }}...</p>
                      <div class="challenge-meta">
                        <el-text type="info" size="small" class="meta-item">赛题ID：{{ challenge.id }}</el-text>
                        <el-text type="info" size="small" class="meta-item">创建者：{{ challenge.creator }}</el-text>
                        <el-text type="info" size="small" class="meta-item">截止时间：{{ formatDate(challenge.deadline) }}</el-text>
                        <el-text type="info" size="small" class="meta-item">提交数：{{ challenge.submission_count || 0 }}</el-text>
                      </div>
                      <div class="challenge-actions">
                        <el-button type="primary" size="small" @click="$router.push(`/challenge/${challenge.id}`)" class="action-button primary-button">
                          <el-icon><Document /></el-icon> 查看详情
                        </el-button>
                        <el-button size="small" @click="downloadChallenge(challenge)" class="action-button download-button">
                          <el-icon><Download /></el-icon> 下载赛题
                        </el-button>
                        <el-button v-if="challenge.external_link" size="small" @click="openExternalLink(challenge.external_link)" class="action-button external-button">
                          <el-icon><Link /></el-icon> 外部链接
                        </el-button>
                      </div>
                    </div>
                  </el-card>
                </div>
                <el-empty v-if="currentChallenges.length === 0" description="暂无当前赛题" />
              </el-tab-pane>
              
              <!-- 历届赛题 -->
              <el-tab-pane label="历届赛题" name="previous">
                <div class="challenges-grid">
                  <el-card class="challenge-card" shadow="hover" v-for="challenge in previousChallenges" :key="challenge.id">
                    <template #header>
                      <div class="challenge-card-header">
                        <span class="challenge-title">{{ challenge.title }}</span>
                        <div class="challenge-tags">
                          <el-tag size="small" type="info" class="type-tag">
                            {{ challenge.type === 'perception' ? '感知' : challenge.type === 'planning' ? '规控' : '综合' }}
                          </el-tag>
                          <el-tag size="small" :type="getDifficultyType(challenge.difficulty)" class="difficulty-tag">
                            {{ challenge.difficulty }}卷
                          </el-tag>
                        </div>
                      </div>
                    </template>
                    <div class="challenge-card-content">
                      <p class="challenge-desc">{{ challenge.description.substring(0, 150) }}...</p>
                      <div class="challenge-meta">
                        <el-text type="info" size="small" class="meta-item">赛题ID：{{ challenge.id }}</el-text>
                        <el-text type="info" size="small" class="meta-item">创建者：{{ challenge.creator }}</el-text>
                        <el-text type="info" size="small" class="meta-item">结束时间：{{ formatDate(challenge.deadline) }}</el-text>
                        <el-text type="info" size="small" class="meta-item">提交数：{{ challenge.submission_count || 0 }}</el-text>
                      </div>
                      <div class="challenge-actions">
                        <el-button type="primary" size="small" @click="$router.push(`/challenge/${challenge.id}`)" class="action-button primary-button">
                          <el-icon><Document /></el-icon> 查看详情
                        </el-button>
                        <el-button size="small" @click="downloadChallenge(challenge)" class="action-button download-button">
                          <el-icon><Download /></el-icon> 下载赛题
                        </el-button>
                        <el-button v-if="challenge.external_link" size="small" @click="openExternalLink(challenge.external_link)" class="action-button external-button">
                          <el-icon><Link /></el-icon> 外部链接
                        </el-button>
                      </div>
                    </div>
                  </el-card>
                </div>
                <el-empty v-if="previousChallenges.length === 0" description="暂无历届赛题" />
              </el-tab-pane>
            </el-tabs>
          </el-card>
        </main>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useChallengeStore, useUserStore } from '../stores/index'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Document, Download, Link, ChatDotRound } from '@element-plus/icons-vue'

const challengeStore = useChallengeStore()
const userStore = useUserStore()
const router = useRouter()

// 标签页状态
const activeTab = ref('current')
// 规则折叠面板状态
const activeRule = ref('1')
// 左侧菜单状态
const activeMenu = ref('challenges')

// 根据时间过滤当前赛题和历届赛题
const currentChallenges = computed(() => {
  const now = new Date()
  return challengeStore.challenges.filter(challenge => new Date(challenge.deadline) > now)
})

const previousChallenges = computed(() => {
  const now = new Date()
  return challengeStore.challenges.filter(challenge => new Date(challenge.deadline) <= now)
})

const getDifficultyType = (difficulty) => {
  switch (difficulty) {
    case 'A': return 'success'
    case 'B': return 'warning'
    case 'C': return 'danger'
    default: return ''
  }
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleString()
}

const downloadChallenge = (challenge) => {
  if (challenge.file_url) {
    challengeStore.downloadChallengeFile(challenge.file_url)
    ElMessage.success(`开始下载：${challenge.title}`)
  } else {
    ElMessage.error('该赛题暂无下载文件')
  }
}

const openExternalLink = (url) => {
  window.open(url, '_blank')
  ElMessage.success('正在打开外部链接')
}

const handleMenuSelect = (key) => {
  activeMenu.value = key
  if (key === 'comments') {
    router.push('/admin')
  }
}

const fetchChallenges = async () => {
  try {
    await challengeStore.fetchChallenges()
  } catch (error) {
    ElMessage.error('获取赛题列表失败')
  }
}

onMounted(() => {
  fetchChallenges()
})
</script>

<style scoped>
/* 主容器样式 */
.container-fluid {
  width: 100%;
  max-width: 100%;
  padding: 0;
  margin: 0;
  min-width: 1200px;
}

.challenges-container {
  padding: 20px;
  background: linear-gradient(135deg, #f0f7ff 0%, #ffffff 100%);
  min-height: 100vh;
  color: #2c3e50;
  min-width: 1200px;
}

.profile-header {
  padding: 20px 0;
  margin-bottom: 30px;
  border-bottom: 1px solid rgba(22, 93, 255, 0.2);
}

.profile-header h2 {
  color: #165dff;
  font-size: 28px;
  font-weight: 700;
  margin: 0;
}

.profile-content {
  display: flex;
  gap: 30px;
  min-width: 1200px;
}

.profile-sidebar {
  width: 250px;
  min-width: 250px;
  flex-shrink: 0;
}

.profile-menu {
  background: #ffffff;
  border: 1px solid rgba(22, 93, 255, 0.2);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
}

.profile-menu :deep(.el-menu-item) {
  color: #333333;
  transition: all 0.3s ease;
}

.profile-menu :deep(.el-menu-item:hover),
.profile-menu :deep(.el-menu-item.is-active) {
  color: #ffffff;
  background-color: #165dff;
}

.profile-main {
  flex: 1;
  min-width: 900px;
}

/* 无侧边栏时的样式 */
.profile-main.full-width {
  margin-left: 0;
  width: 100%;
}

/* 信息卡片样式 */
.info-card {
  margin-bottom: 30px;
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.info-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.2);
}

/* 卡片头部样式 */
.card-header {
  font-size: 20px;
  font-weight: 600;
  color: #165dff;
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 15px 20px;
  border-bottom: 1px solid rgba(22, 93, 255, 0.1);
}

/* 赛事介绍样式 */
.event-intro {
  padding: 30px;
}

.intro-content h3 {
  color: #165dff;
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 20px;
}

.intro-content p {
  color: #64748b;
  font-size: 16px;
  line-height: 1.8;
  margin-bottom: 15px;
}

/* 赛事规则样式 */
.event-rules {
  padding: 0 30px 30px;
}

.rules-accordion {
  width: 100%;
}

:deep(.el-accordion) {
  --el-accordion-header-bg-color: rgba(22, 93, 255, 0.05);
  --el-accordion-header-color: #165dff;
  --el-accordion-header-border-color: rgba(22, 93, 255, 0.1);
  --el-accordion-content-bg-color: rgba(255, 255, 255, 0.98);
  --el-accordion-content-color: #64748b;
  --el-accordion-content-border-color: rgba(22, 93, 255, 0.1);
}

:deep(.el-accordion__header) {
  font-weight: 600;
  font-size: 16px;
  border-radius: 8px;
  transition: all 0.3s ease;
}

:deep(.el-accordion__header:hover) {
  background-color: rgba(22, 93, 255, 0.1);
}

:deep(.el-accordion__header.is-active) {
  background-color: rgba(22, 93, 255, 0.15);
}

:deep(.el-accordion__content) {
  padding: 20px;
  border-radius: 0 0 8px 8px;
}

:deep(.el-accordion__content p) {
  margin-bottom: 10px;
  line-height: 1.6;
}

:deep(.el-accordion__content p:last-child) {
  margin-bottom: 0;
}

/* 赛题标签页卡片 */
.challenges-tabs-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
}

/* 标签页样式 */
.challenges-tabs {
  margin-top: 20px;
}

:deep(.el-tabs__header) {
  margin-bottom: 20px;
}

:deep(.el-tabs__nav) {
  background: rgba(22, 93, 255, 0.05);
  padding: 8px;
  border-radius: 8px;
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
  background: rgba(22, 93, 255, 0.15);
}

:deep(.el-tabs__item:hover) {
  color: #165dff;
}

:deep(.el-tabs__active-bar) {
  background-color: #165dff;
}

/* 赛题网格布局 */
.challenges-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 20px;
  padding: 0 20px 20px;
}

/* 赛题卡片样式 */
.challenge-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  height: 100%;
}

.challenge-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.2);
}

.challenge-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  border-bottom: 1px solid rgba(22, 93, 255, 0.1);
}

.challenge-tags {
  display: flex;
  gap: 8px;
  align-items: center;
}

.challenge-title-block {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.challenge-id {
  color: #165dff;
  font-size: 12px;
  font-weight: 600;
  background: rgba(22, 93, 255, 0.08);
  border: 1px solid rgba(22, 93, 255, 0.14);
  border-radius: 999px;
  padding: 2px 8px;
  width: fit-content;
}

.challenge-title {
  color: #2c3e50;
  font-weight: 600;
  font-size: 18px;
  line-height: 1.4;
}

.difficulty-tag {
  font-size: 12px;
  font-weight: 500;
  padding: 4px 8px;
}

.type-tag {
  font-size: 12px;
  font-weight: 500;
  padding: 4px 8px;
}

.challenge-card-content {
  padding: 20px;
}

.challenge-desc {
  color: #64748b;
  line-height: 1.6;
  margin-bottom: 20px;
  font-size: 14px;
}

.challenge-meta {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
  padding: 15px;
  background: rgba(22, 93, 255, 0.05);
  border-radius: 8px;
  border: 1px solid rgba(22, 93, 255, 0.1);
}

.meta-item {
  color: #64748b;
  font-size: 13px;
  display: flex;
  align-items: center;
  gap: 8px;
}

/* 操作按钮 */
.challenge-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.action-button {
  border-radius: 6px;
  font-weight: 500;
  transition: all 0.3s ease;
  font-size: 13px;
  padding: 6px 16px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.primary-button {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  border: none;
  color: #ffffff;
}

.primary-button:hover {
  background: linear-gradient(135deg, #0f3460 0%, #165dff 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.4);
}

.download-button {
  background: rgba(22, 93, 255, 0.1);
  border: 1px solid rgba(22, 93, 255, 0.2);
  color: #165dff;
}

.download-button:hover {
  background: rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.3);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.3);
}

.external-button {
  background: rgba(0, 128, 0, 0.1);
  border: 1px solid rgba(0, 128, 0, 0.2);
  color: #008000;
}

.external-button:hover {
  background: rgba(0, 128, 0, 0.15);
  border-color: rgba(0, 128, 0, 0.3);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 128, 0, 0.3);
}

/* 空状态样式 */
.el-empty {
  margin-top: 50px;
  color: #a0aec0;
}

/* 图标样式 */
:deep(.el-icon) {
  font-size: 14px;
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .challenges-container,
  .challenges-grid,
  .challenge-card {
    min-width: 1200px;
  }
  
  .challenges-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
</style>