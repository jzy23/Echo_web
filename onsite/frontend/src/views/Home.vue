<template>
  <div class="home">
    <div class="background-overlay"></div>
    <div class="container-fluid">
      <main class="tech-main">
        <!-- 月表环境与地外车展示 -->
        <div class="hero-section">
          <div class="hero-content">
            <h2 class="hero-title">探索地外表面，测试智能算法</h2>
            <p class="hero-desc">在真实的月表环境中测试和优化您的地外车控制算法，挑战极限，追求卓越</p>
          </div>
          <div class="media-gallery">
            <div class="media-item">
              <el-image 
                src="/onsite/images/moon1.jpg" 
                fit="cover"
                class="hero-image"
                :preview-src-list="['/onsite/images/moon1.jpg']"
              >
                <template #placeholder>
                  <div class="image-placeholder">
                    <el-icon class="image-loading-icon"><Loading /></el-icon>
                    <span>月表环境加载中...</span>
                  </div>
                </template>
              </el-image>
              <div class="media-caption">月表环境</div>
            </div>
            <div class="media-item">
              <el-image 
                src="/onsite/images/moon2.jpeg" 
                fit="cover"
                class="hero-image"
                :preview-src-list="['/onsite/images/moon2.jpeg']"
              >
                <template #placeholder>
                  <div class="image-placeholder">
                    <el-icon class="image-loading-icon"><Loading /></el-icon>
                    <span>地外车加载中...</span>
                  </div>
                </template>
              </el-image>
              <div class="media-caption">地外车</div>
            </div>
          </div>
        </div>
        
        <div class="welcome-section">
          <h2 class="tech-title">欢迎来到地外车控制算法测试平台</h2>
          <div class="welcome-subtitle">探索地外表面，测试智能算法</div>
          <p class="welcome-desc">这是一个用于测试和评价地外车控制算法的平台，您可以在这里：</p>
          <div class="feature-grid">
            <div class="feature-item" @click="navigateToLatestChallenge">
              <el-icon class="feature-icon"><DocumentChecked /></el-icon>
              <h4>浏览和下载最新的赛题</h4>
            </div>
            <div class="feature-item" @click="navigateToLatestChallenge">
              <el-icon class="feature-icon"><UploadFilled /></el-icon>
              <h4>提交您的算法实现</h4>
            </div>
            <div class="feature-item" @click="navigateToRankings">
              <el-icon class="feature-icon"><DataAnalysis /></el-icon>
              <h4>查看算法的性能评价和排名</h4>
            </div>
            <div class="feature-item" @click="navigateToDiscussion">
              <el-icon class="feature-icon"><ChatDotRound /></el-icon>
              <h4>参与算法竞赛和交流</h4>
            </div>
          </div>
        </div>
        <div class="stats-section">
          <h3 class="section-title">平台统计</h3>
          <el-row :gutter="20">
            <el-col :span="8">
              <el-card class="stat-card" shadow="hover">
                <template #header>
                  <div class="card-header">
                    <el-icon class="card-icon"><Document /></el-icon>
                    <span>总赛题数</span>
                  </div>
                </template>
                <div class="card-content">
                  <el-statistic 
                    title="当前赛题数量" 
                    :value="stats.challenges" 
                    suffix="个" 
                    :precision="0"
                    value-style="color: #4299e1; font-size: 24px;"
                    title-style="color: #718096; font-size: 14px;"
                  />
                </div>
              </el-card>
            </el-col>
            <el-col :span="8">
              <el-card class="stat-card" shadow="hover">
                <template #header>
                  <div class="card-header">
                    <el-icon class="card-icon"><Upload /></el-icon>
                    <span>总提交数</span>
                  </div>
                </template>
                <div class="card-content">
                  <el-statistic 
                    title="算法提交总数" 
                    :value="stats.submissions" 
                    suffix="次" 
                    :precision="0"
                    value-style="color: #4299e1; font-size: 24px;"
                    title-style="color: #718096; font-size: 14px;"
                  />
                </div>
              </el-card>
            </el-col>
            <el-col :span="8">
              <el-card class="stat-card" shadow="hover">
                <template #header>
                  <div class="card-header">
                    <el-icon class="card-icon"><User /></el-icon>
                    <span>活跃用户</span>
                  </div>
                </template>
                <div class="card-content">
                  <el-statistic 
                    title="平台活跃用户" 
                    :value="stats.users" 
                    suffix="人" 
                    :precision="0"
                    value-style="color: #4299e1; font-size: 24px;"
                    title-style="color: #718096; font-size: 14px;"
                  />
                </div>
              </el-card>
            </el-col>
          </el-row>
        </div>
        
        <!-- 第四届OnSite自动驾驶算法挑战赛 -->
        <div class="competition-section">
          <div class="competition-banner">
            <div class="competition-badge">
              <el-icon class="badge-icon"><Star /></el-icon>
              <span>重磅赛事</span>
            </div>
            <h2 class="competition-title">第四届 OnSite 自动驾驶算法挑战赛</h2>
            <p class="competition-subtitle">全面升级，更具挑战性、更贴近前沿发展需求</p>
          </div>
          
          <div class="competition-content">
            <div class="competition-info">
              <h3 class="info-title">比赛概要</h3>
              <p class="info-desc">
                本届赛事初步规划设置以下赛道：感知—规划—控制综合赛道、非结构化道路赛道、乘用车行车 3DGS 赛道、训测一体场景生成赛道，以及面向特定应用场景的专项赛道，如大件运输、港区调度、开放水域、地外环境等。
              </p>
              
              <h3 class="info-title">赛道设置</h3>
              <div class="track-list">
                <div class="track-item">
                  <el-icon class="track-icon"><Star /></el-icon>
                  <span>感知—规划—控制综合赛道</span>
                </div>
                <div class="track-item">
                  <el-icon class="track-icon"><Cpu /></el-icon>
                  <span>非结构化道路赛道</span>
                </div>
                <div class="track-item">
                  <el-icon class="track-icon"><Document /></el-icon>
                  <span>乘用车行车 3DGS 赛道</span>
                </div>
                <div class="track-item">
                  <el-icon class="track-icon"><Upload /></el-icon>
                  <span>训测一体场景生成赛道</span>
                </div>
                <div class="track-item">
                  <el-icon class="track-icon"><DocumentChecked /></el-icon>
                  <span>地外环境专项赛道</span>
                </div>
              </div>
              
              <h3 class="info-title">参赛流程</h3>
              <ul class="process-list">
                <li>1. 实名注册账号（后续将开放报名通道）</li>
                <li>2. 扫描微信二维码加入赛事交流群</li>
                <li>3. 根据各赛道要求研发智能驾驶算法</li>
                <li>4. 按规定格式提交至官方平台进行统一评测</li>
              </ul>
              
              <h3 class="info-title">奖励设置</h3>
              <div class="reward-list">
                <div class="reward-item">
                  <el-icon class="reward-icon"><Star /></el-icon>
                  <span>国家自然科学基金委员会提供基金申请及结题评审加分</span>
                </div>
                <div class="reward-item">
                  <el-icon class="reward-icon"><Document /></el-icon>
                  <span>中国汽车工程学会提供优胜团队与行业领军企业产研对接机会</span>
                </div>
                <div class="reward-item">
                  <el-icon class="reward-icon"><DataAnalysis /></el-icon>
                  <span>各赛道前三名将获得相应奖金支持</span>
                </div>
              </div>
              
              <h3 class="info-title">联系方式</h3>
              <div class="contact-info">
                <div class="contact-item">
                  <el-icon class="contact-icon"><Link /></el-icon>
                  <span>联系邮箱: onsite_challenge@163.com</span>
                </div>
                <div class="contact-item">
                  <el-icon class="contact-icon"><ChatDotRound /></el-icon>
                  <span>联系人: 田野 13817700049 / 周昕 18016897009 / 叶轶淳 17317514952</span>
                </div>
              </div>
              
              <div class="competition-action">
                <el-button type="primary" size="large" @click="openOnSiteLink" class="competition-btn">
                  <el-icon><Link /></el-icon>
                  了解更多详情
                </el-button>
              </div>
            </div>
            
            <div class="competition-sidebar">
              <div class="sidebar-card">
                <h4 class="sidebar-title">组织架构</h4>
                <div class="org-info">
                  <div class="org-item">
                    <span class="org-label">指导单位:</span>
                    <span class="org-value">国家自然科学基金委员会工程与材料科学部、中国汽车工程学会</span>
                  </div>
                  <div class="org-item">
                    <span class="org-label">主办单位:</span>
                    <span class="org-value">同济大学、国家智能网联汽车创新中心</span>
                  </div>
                  <div class="org-item">
                    <span class="org-label">协办单位:</span>
                    <span class="org-value">浙江大学、上海交通大学、清华大学、武汉理工大学、吉林大学、智能汽车安全技术全国重点实验室</span>
                  </div>
                </div>
              </div>
              
              <div class="sidebar-card">
                <h4 class="sidebar-title">重要日期</h4>
                <p class="date-info">比赛日程仍在进一步确认和优化中，敬请关注官方通知。</p>
              </div>
              
              <div class="sidebar-card">
                <h4 class="sidebar-title">评价体系</h4>
                <div class="evaluation-tags">
                  <el-tag type="info">安全性</el-tag>
                  <el-tag type="info">效率性</el-tag>
                  <el-tag type="info">舒适性</el-tag>
                  <el-tag type="info">合规性</el-tag>
                </div>
              </div>
            </div>
          </div>
        </div>
        
        <!-- 最新赛事 -->
        <div class="events-section">
          <h3 class="section-title">最新赛事</h3>
          <el-row :gutter="20">
            <el-col :span="8" v-for="event in latestEvents" :key="event.id">
              <el-card class="event-card" shadow="hover" @click="navigateToChallenges">
                <template #header>
                  <div class="card-header">
                    <el-icon class="card-icon"><Calendar /></el-icon>
                    <span>{{ event.title }}</span>
                  </div>
                </template>
                <div class="card-content">
                  <el-image 
                    :src="event.image" 
                    fit="cover"
                    class="event-image"
                  ></el-image>
                  <p class="event-desc">{{ event.description.substring(0, 80) }}...</p>
                  <div class="event-meta">
                    <el-text type="info" size="small">{{ event.date }}</el-text>
                  </div>
                </div>
              </el-card>
            </el-col>
          </el-row>
        </div>
        
        <!-- 赛事回顾 -->
        <div class="events-section">
          <h3 class="section-title">赛事回顾</h3>
          <el-row :gutter="20">
            <el-col :span="6" v-for="event in events" :key="event.id">
              <el-card class="event-card" shadow="hover" @click="openEventLink(event.page_url)">
                <template #header>
                  <div class="card-header">
                    <el-icon class="card-icon"><Calendar /></el-icon>
                    <span>{{ event.title }}</span>
                  </div>
                </template>
                <div class="card-content">
                  <el-image 
                    :src="event.image" 
                    fit="cover"
                    class="event-image"
                  ></el-image>
                  <p class="event-desc">{{ event.description.substring(0, 80) }}...</p>
                  <div class="event-meta">
                    <el-text type="info" size="small">{{ event.date }}</el-text>
                  </div>
                </div>
              </el-card>
            </el-col>
          </el-row>
        </div>
        
        <!-- 新闻发布 -->
        <div class="news-section">
          <h3 class="section-title">新闻发布</h3>
          <el-timeline>
            <el-timeline-item 
              v-for="news in newsList" 
              :key="news.id"
              :timestamp="news.date"
              placement="top"
              class="news-item"
            >
              <el-card shadow="hover" class="news-card">
                <h4 class="news-title">{{ news.title }}</h4>
                <p class="news-content">{{ news.content.substring(0, 150) }}...</p>
                <el-button type="text" size="small" class="news-more" @click="openNewsLink(news.page_url)">查看更多</el-button>
              </el-card>
            </el-timeline-item>
          </el-timeline>
        </div>
        
        <!-- 友情链接 -->
        <div class="links-section">
          <h3 class="section-title">友情链接</h3>
          <div class="links-container">
            <el-link 
              v-for="link in links" 
              :key="link.id"
              :href="link.url"
              :underline="false"
              target="_blank"
              class="friend-link"
            >
              <el-icon class="link-icon"><Link /></el-icon>
              {{ link.name }}
            </el-link>
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore, useChallengeStore } from '../stores/index'
import { api } from '../stores/index'
import { ElMessage } from 'element-plus'
import { 
  DocumentChecked, UploadFilled, DataAnalysis, ChatDotRound,
  Upload, User, Star, Calendar, Link, Loading, Cpu, Document
} from '@element-plus/icons-vue'

const router = useRouter()

const userStore = useUserStore()
const challengeStore = useChallengeStore()
const activeIndex = ref('/')

const stats = ref({
  challenges: 0,
  submissions: 0,
  users: 0
})

// 从数据库获取当前赛事
const latestEvents = computed(() => {
  // 避免每次计算都创建新的Date对象
  const now = new Date()
  // 过滤出当前赛事（截止日期在当前日期之后）
  const currentChallenges = challengeStore.challenges.filter(challenge => {
    try {
      return new Date(challenge.deadline) > now
    } catch (e) {
      return false
    }
  })
  // 按截止日期排序，最近的排在前面
  currentChallenges.sort((a, b) => {
    try {
      return new Date(a.deadline) - new Date(b.deadline)
    } catch (e) {
      return 0
    }
  })
  // 最多显示3个最新赛事
  return currentChallenges.slice(0, 3).map(challenge => ({
    id: challenge.id,
    title: challenge.title,
    description: challenge.description || '',
    date: challenge.deadline ? new Date(challenge.deadline).toLocaleDateString() : '',
    image: 'https://images.unsplash.com/photo-1581493752352-42b81692207f?w=600&h=400&fit=crop'
  }))
})

// 赛事回顾数据
const events = ref([])

// 新闻发布数据
const newsList = ref([])

// 加载赛事回顾数据
const loadEvents = async () => {
  try {
    const response = await api.get('tools/events/')
    // 只有当数据不同时才更新，避免不必要的UI更新
    if (JSON.stringify(events.value) !== JSON.stringify(response.data)) {
      events.value = response.data
    }
  } catch (error) {
    console.error('获取赛事回顾失败:', error)
    ElMessage.error('获取赛事回顾失败')
  }
}

// 加载新闻发布数据
const loadNews = async () => {
  try {
    const response = await api.get('tools/news/')
    // 过滤2026年之前的新闻
    const filteredNews = response.data.filter(news => {
      const year = parseInt(news.date?.split('-')[0]) || 0
      return year >= 2026
    })
    // 只有当数据不同时才更新，避免不必要的UI更新
    if (JSON.stringify(newsList.value) !== JSON.stringify(filteredNews)) {
      newsList.value = filteredNews
    }
  } catch (error) {
    console.error('获取新闻发布失败:', error)
    ElMessage.error('获取新闻发布失败')
  }
}

// 友情链接数据
const links = ref([
  {
    id: 1,
    name: '中国探月工程',
    url: 'https://www.clep.org.cn/'
  },
  {
    id: 2,
    name: 'NASA地外探索',
    url: 'https://www.nasa.gov/moon/'
  },
  {
    id: 3,
    name: 'ESA地外计划',
    url: 'https://www.esa.int/Science_Exploration/Space_Science/Lunar_Exploration'
  },
  {
    id: 4,
    name: 'IEEE机器人与自动化协会',
    url: 'https://www.ieee-ras.org/'
  },
  {
    id: 5,
    name: '中国自动化学会',
    url: 'http://www.caa.org.cn/'
  },
  {
    id: 6,
    name: 'OnSite自动驾驶算法挑战赛',
    url: 'https://www.onsite.com.cn/'
  }
])

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleString()
}

const logout = () => {
  userStore.logout()
  ElMessage.success('退出登录成功')
  window.location.href = '/onsite/'  
}

const openNewsLink = (url) => {
  if (url.startsWith('/')) {
    // 内部路由跳转
    router.push(url)
  } else {
    // 外部链接在新窗口打开
    window.open(url, '_blank')
  }
}

const openEventLink = (url) => {
  if (url.startsWith('/')) {
    // 内部路由跳转
    router.push(url)
  } else {
    // 外部链接在新窗口打开
    window.open(url, '_blank')
  }
}

const navigateToChallenges = () => {
  router.push('/challenges')
}

const navigateToLatestChallenge = () => {
  const now = new Date()
  // 过滤出当前赛事（截止日期在当前日期之后）
  const currentChallenges = challengeStore.challenges.filter(challenge => new Date(challenge.deadline) > now)
  // 按截止日期排序，最近的排在前面
  currentChallenges.sort((a, b) => new Date(a.deadline) - new Date(b.deadline))
  
  if (currentChallenges.length > 0) {
    // 如果有最新赛题，跳转到赛题详情页
    router.push(`/challenge/${currentChallenges[0].id}`)
  } else {
    // 如果没有赛题，跳转到赛题列表页
    router.push('/challenges')
  }
}

const navigateToRankings = () => {
  // 跳转到用户中心的排名页面
  router.push('/profile?active=rankings')
}

const navigateToDiscussion = () => {
  // 跳转到讨论页面
  router.push('/discussion')
}

const openOnSiteLink = () => {
  // 打开OnSite挑战赛官网
  window.open('https://www.onsite.com.cn/#/dist/announcement4', '_blank')
}

const fetchStats = async () => {
  try {
    // 从API获取统计数据
    const response = await api.get('stats/platform/')
    // 只有当数据不同时才更新，避免不必要的UI更新
    if (JSON.stringify(stats.value) !== JSON.stringify(response.data)) {
      stats.value = response.data
    }
  } catch (error) {
    console.error('获取统计数据失败:', error)
    // 如果API调用失败，只在当前值不是默认值时才设置默认值
    if (stats.value.challenges !== 0 || stats.value.submissions !== 0 || stats.value.users !== 0) {
      stats.value = {
        challenges: 0,
        submissions: 0,
        users: 0
      }
    }
  }
}

const fetchChallenges = async () => {
  try {
    await challengeStore.fetchChallenges()
  } catch (error) {
    ElMessage.error('获取赛事数据失败')
  }
}

onMounted(() => {
  fetchStats()
  fetchChallenges()
  loadEvents()
  loadNews()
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

/* 全局蓝灰科技风样式 */
.home {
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

/* 欢迎区域 */
.welcome-section {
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

.welcome-subtitle {
  color: #64748b;
  font-size: 16px;
  margin-bottom: 20px;
  font-weight: 500;
}

.welcome-desc {
  color: #2c3e50;
  font-size: 16px;
  margin-bottom: 40px;
  line-height: 1.6;
}

/* 特性网格 */
.feature-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-top: 30px;
  width: 100%;
  min-width: 1140px;
}

.feature-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20px;
  background: rgba(66, 153, 225, 0.1);
  border-radius: 8px;
  border: 1px solid rgba(66, 153, 225, 0.2);
  transition: all 0.3s ease;
  min-width: 200px;
  cursor: pointer;
}

.feature-item:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 25px rgba(66, 153, 225, 0.3);
  background: rgba(66, 153, 225, 0.15);
}

.feature-icon {
  font-size: 32px;
  color: #4299e1;
  margin-bottom: 15px;
}

.feature-item h4 {
  margin: 0;
  color: #2c3e50;
  font-size: 16px;
  font-weight: 600;
  text-align: center;
}

/* 统计区域 */
.section-title {
  color: #165dff;
  font-size: 22px;
  font-weight: 600;
  margin-bottom: 25px;
  letter-spacing: 0.5px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.section-title::after {
  content: '';
  flex: 1;
  height: 1px;
  background: linear-gradient(to right, #4299e1, transparent);
}

.stats-section {
  margin-bottom: 40px;
  width: 100%;
  min-width: 1140px;
}

/* 卡片样式 */
.stat-card,
.challenge-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  width: 100%;
  min-width: 350px;
}

.stat-card:hover,
.challenge-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.2);
}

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

.card-content {
  padding: 20px;
}

/* 挑战卡片 */
.challenge-title {
  font-size: 16px;
  font-weight: 600;
  color: #2c3e50;
}

.challenge-desc {
  color: #64748b;
  line-height: 1.6;
  margin-bottom: 20px;
}

.challenge-meta {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
}

.difficulty-tag {
  align-self: flex-start;
}

.challenge-deadline {
  font-size: 12px;
  color: #a0aec0;
}

/* 按钮样式 */
.tech-button {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  border: none;
  border-radius: 6px;
  font-weight: 600;
  transition: all 0.3s ease;
  min-width: 80px;
}

.tech-button:hover {
  background: linear-gradient(135deg, #0f3460 0%, #165dff 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.4);
}

.card-actions {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

/* 最新挑战区域 */
.latest-challenges {
  margin-top: 40px;
  width: 100%;
  min-width: 1140px;
}

/* 响应式设计 */
@media (max-width: 1400px) {
  .header-content,
  .tech-main {
    max-width: 100%;
  }
}

/* 强制宽屏模式，禁用移动端窄屏布局 */
@media (max-width: 1200px) {
  .container-fluid,
  .home,
  .tech-header,
  .header-content,
  .tech-main,
  .welcome-section,
  .feature-grid,
  .stats-section,
  .latest-challenges {
    min-width: 1200px;
  }
  
  .feature-grid {
    grid-template-columns: repeat(4, 1fr);
  }
  
  .el-row {
    width: 100%;
  }
  
  .el-col {
    width: calc(33.333% - 20px);
    min-width: 350px;
  }
}

/* 英雄区域样式 */
.hero-section {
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

.hero-title {
  color: #165dff;
  font-size: 36px;
  font-weight: 700;
  margin-bottom: 20px;
  letter-spacing: 1px;
}

.hero-desc {
  color: #2c3e50;
  font-size: 18px;
  margin-bottom: 40px;
  line-height: 1.6;
}

.media-gallery {
  display: flex;
  gap: 20px;
  justify-content: center;
  margin-top: 30px;
  flex-wrap: wrap;
}

.media-item {
  flex: 1;
  min-width: 400px;
  max-width: 500px;
}

.hero-image {
  width: 100%;
  height: 300px;
  object-fit: cover;
  border-radius: 8px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.3);
  transition: all 0.3s ease;
}

.hero-image:hover {
  transform: scale(1.02);
  box-shadow: 0 8px 24px rgba(66, 153, 225, 0.4);
}

.media-caption {
  margin-top: 10px;
  color: #a0aec0;
  font-size: 14px;
  text-align: center;
}

.image-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 300px;
  background: rgba(66, 153, 225, 0.1);
  border-radius: 8px;
  color: #a0aec0;
}

.image-loading-icon {
  font-size: 48px;
  margin-bottom: 10px;
  color: #4299e1;
}

/* 赛事回顾样式 */
.events-section {
  margin-bottom: 40px;
  width: 100%;
  min-width: 1140px;
}

.event-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  width: 100%;
  min-width: 250px;
  cursor: pointer;
}

.event-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.3);
  background: rgba(22, 93, 255, 0.02);
}

.event-desc {
  color: #64748b;
  line-height: 1.6;
  margin-bottom: 15px;
  font-size: 14px;
}



.event-meta {
  display: flex;
  justify-content: flex-end;
  margin-bottom: 10px;
}

/* 新闻发布样式 */
.news-section {
  margin-bottom: 40px;
  width: 100%;
  min-width: 1140px;
}

.news-item {
  margin-bottom: 30px;
}

.news-card {
  background: rgba(255, 255, 255, 0.98);
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
  width: 100%;
}

.news-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.15);
  border-color: rgba(22, 93, 255, 0.2);
}

.news-title {
  color: #165dff;
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 15px;
}

.news-content {
  color: #2c3e50;
  line-height: 1.6;
  margin-bottom: 20px;
  font-size: 16px;
}

.news-more {
  color: #165dff;
  font-weight: 500;
}

:deep(.el-timeline-item__timestamp) {
  color: #64748b;
  font-size: 14px;
}

/* 友情链接样式 */
.links-section {
  margin-bottom: 40px;
  width: 100%;
  min-width: 1140px;
}

.links-container {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
  background: rgba(255, 255, 255, 0.98);
  padding: 30px;
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(22, 93, 255, 0.1);
  min-width: 1140px;
  box-sizing: border-box;
}

.friend-link {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 10px 20px;
  background: rgba(22, 93, 255, 0.08);
  border-radius: 6px;
  color: #2c3e50;
  font-weight: 500;
  transition: all 0.3s ease;
  min-width: 150px;
  border: 1px solid rgba(22, 93, 255, 0.1);
}

.friend-link:hover {
  background: rgba(22, 93, 255, 0.15);
  color: #165dff;
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.2);
  border-color: rgba(22, 93, 255, 0.2);
}

.link-icon {
  font-size: 16px;
  color: #165dff;
}

/* 页脚样式 */
.tech-footer {
  background: rgba(255, 255, 255, 0.98);
  border-top: 1px solid rgba(22, 93, 255, 0.1);
  padding: 40px 30px;
  margin-top: 60px;
  width: 100%;
  min-width: 1200px;
  box-sizing: border-box;
  box-shadow: 0 -2px 12px rgba(0, 0, 0, 0.08);
  position: relative;
  z-index: 10;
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

/* 第四届OnSite挑战赛样式 */
.competition-section {
  background: linear-gradient(135deg, rgba(22, 93, 255, 0.05) 0%, rgba(255, 255, 255, 0.98) 100%);
  padding: 40px;
  border-radius: 16px;
  margin-bottom: 40px;
  box-shadow: 0 8px 32px rgba(22, 93, 255, 0.12);
  border: 1px solid rgba(22, 93, 255, 0.15);
  width: 100%;
  min-width: 1140px;
  box-sizing: border-box;
}

.competition-banner {
  text-align: center;
  margin-bottom: 40px;
  padding-bottom: 30px;
  border-bottom: 1px solid rgba(22, 93, 255, 0.15);
}

.competition-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #ffd700 0%, #ffb700 100%);
  color: #8b4513;
  padding: 8px 20px;
  border-radius: 20px;
  font-weight: 600;
  font-size: 14px;
  margin-bottom: 20px;
}

.badge-icon {
  font-size: 16px;
}

.competition-title {
  color: #165dff;
  font-size: 32px;
  font-weight: 700;
  margin-bottom: 15px;
  letter-spacing: 1px;
}

.competition-subtitle {
  color: #64748b;
  font-size: 18px;
  font-weight: 500;
}

.competition-content {
  display: flex;
  gap: 40px;
}

.competition-info {
  flex: 2;
}

.competition-sidebar {
  flex: 1;
}

.info-title {
  color: #2c3e50;
  font-size: 20px;
  font-weight: 600;
  margin-bottom: 15px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.info-title::before {
  content: '';
  width: 4px;
  height: 20px;
  background: linear-gradient(135deg, #165dff 0%, #4299e1 100%);
  border-radius: 2px;
}

.info-desc {
  color: #4a5568;
  line-height: 1.8;
  margin-bottom: 30px;
  font-size: 16px;
}

.track-list {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 15px;
  margin-bottom: 30px;
}

.track-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 15px 20px;
  background: rgba(255, 255, 255, 0.9);
  border: 1px solid rgba(22, 93, 255, 0.15);
  border-radius: 10px;
  transition: all 0.3s ease;
}

.track-item:hover {
  background: rgba(22, 93, 255, 0.08);
  border-color: rgba(22, 93, 255, 0.3);
  transform: translateY(-2px);
}

.track-icon {
  font-size: 20px;
  color: #165dff;
}

.track-item span {
  color: #2c3e50;
  font-weight: 500;
  font-size: 15px;
}

.process-list {
  list-style: none;
  padding-left: 0;
  margin-bottom: 30px;
}

.process-list li {
  position: relative;
  padding-left: 25px;
  padding-bottom: 12px;
  color: #4a5568;
  font-size: 16px;
  line-height: 1.6;
}

.process-list li::before {
  content: '';
  position: absolute;
  left: 0;
  top: 6px;
  width: 8px;
  height: 8px;
  background: #165dff;
  border-radius: 50%;
}

.reward-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 30px;
}

.reward-item {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  padding: 15px 20px;
  background: rgba(255, 215, 0, 0.08);
  border: 1px solid rgba(255, 215, 0, 0.3);
  border-radius: 10px;
}

.reward-icon {
  font-size: 20px;
  color: #ffd700;
  flex-shrink: 0;
}

.reward-item span {
  color: #2c3e50;
  font-size: 15px;
  line-height: 1.6;
}

.contact-info {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 30px;
}

.contact-item {
  display: flex;
  align-items: center;
  gap: 12px;
  color: #4a5568;
  font-size: 15px;
}

.contact-icon {
  font-size: 18px;
  color: #4299e1;
}

.competition-action {
  text-align: center;
}

.competition-btn {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  border: none;
  padding: 14px 40px;
  font-size: 16px;
  font-weight: 600;
  border-radius: 8px;
  transition: all 0.3s ease;
}

.competition-btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 8px 24px rgba(22, 93, 255, 0.4);
}

.sidebar-card {
  background: rgba(255, 255, 255, 0.95);
  border: 1px solid rgba(22, 93, 255, 0.15);
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 20px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.06);
}

.sidebar-title {
  color: #165dff;
  font-size: 16px;
  font-weight: 600;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px solid rgba(22, 93, 255, 0.15);
}

.org-info {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.org-item {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.org-label {
  color: #a0aec0;
  font-size: 12px;
  font-weight: 500;
}

.org-value {
  color: #2c3e50;
  font-size: 14px;
  line-height: 1.6;
}

.date-info {
  color: #64748b;
  font-size: 14px;
  line-height: 1.6;
}

.evaluation-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

/* 针对特殊小屏幕设备的最小适配 */
@media (max-width: 768px) {
  html, body {
    min-width: 1200px;
    overflow-x: auto;
  }
  
  .container-fluid,
  .home,
  .tech-header,
  .header-content,
  .tech-main,
  .welcome-section,
  .feature-grid,
  .stats-section,
  .latest-challenges,
  .events-section,
  .news-section,
  .links-section,
  .hero-section,
  .links-container,
  .tech-footer {
    min-width: 1200px;
    width: 1200px;
  }
  
  .feature-grid {
    grid-template-columns: repeat(4, 1fr);
    width: 1200px;
  }
  
  .el-row {
    width: 1200px;
  }
  
  .el-col {
    width: calc(33.333% - 20px);
    min-width: 350px;
  }
  
  .header-content {
    padding: 0 30px;
    flex-direction: row;
    height: 60px;
    gap: 0;
  }
  
  .tech-main {
    padding: 40px 30px;
  }
  
  .welcome-section,
  .hero-section {
    padding: 50px;
  }
  
  .tech-title {
    font-size: 28px;
  }
  
  .header-content h1 {
    font-size: 20px;
  }
  
  :deep(.el-menu) {
    width: auto;
  }
  
  :deep(.el-menu-item) {
    padding: 0 15px;
  }
}
</style>