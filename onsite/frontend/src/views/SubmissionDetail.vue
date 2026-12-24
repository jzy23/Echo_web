<template>
  <div class="submission-detail-container">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>提交详情</span>
          <el-tag :type="getStatusType(submissionStore.currentSubmission?.status)">
            {{ getStatusText(submissionStore.currentSubmission?.status) }}
          </el-tag>
        </div>
      </template>
      <div v-if="submissionStore.currentSubmission" class="submission-detail">
        <div class="submission-info">
          <h3>基本信息</h3>
          <el-descriptions :column="2" border>
            <el-descriptions-item label="提交者">{{ submissionStore.currentSubmission.user }}</el-descriptions-item>
            <el-descriptions-item label="赛题">{{ submissionStore.currentSubmission.challenge }}</el-descriptions-item>
            <el-descriptions-item label="提交时间">{{ formatDate(submissionStore.currentSubmission.created_at) }}</el-descriptions-item>
            <el-descriptions-item label="更新时间">{{ formatDate(submissionStore.currentSubmission.updated_at) }}</el-descriptions-item>
            <el-descriptions-item label="得分">{{ submissionStore.currentSubmission.score }}</el-descriptions-item>
            <el-descriptions-item label="执行时间">{{ submissionStore.currentSubmission.execution_time }} 秒</el-descriptions-item>
            <el-descriptions-item label="内存使用">{{ submissionStore.currentSubmission.memory_usage }} MB</el-descriptions-item>
          </el-descriptions>
          <div class="submission-actions">
            <el-button type="primary" @click="downloadSubmission(submissionStore.currentSubmission.file_url)">下载提交文件</el-button>
            <!-- 仅对待评测或评测中的提交显示撤回按钮 -->
            <el-button type="danger" @click="withdrawSubmission(submissionStore.currentSubmission.id)" v-if="canWithdraw(submissionStore.currentSubmission.status)">撤回提交</el-button>
            <!-- 显示KPI评估报告 -->
            <el-button type="info" @click="openKpiReport" v-if="submissionStore.currentSubmission.kpi_html_file_url">查看KPI评估报告</el-button>
          </div>
        </div>
        <div class="evaluation-section" v-if="submissionStore.currentSubmission.evaluation">
          <h3>评测结果</h3>
          <el-descriptions :column="3" border>
            <el-descriptions-item label="准确率">{{ submissionStore.currentSubmission.evaluation.accuracy }}</el-descriptions-item>
            <el-descriptions-item label="效率">{{ submissionStore.currentSubmission.evaluation.efficiency }}</el-descriptions-item>
            <el-descriptions-item label="鲁棒性">{{ submissionStore.currentSubmission.evaluation.robustness }}</el-descriptions-item>
            <el-descriptions-item label="评价者">{{ submissionStore.currentSubmission.evaluation.evaluator }}</el-descriptions-item>
            <el-descriptions-item label="评价时间">{{ formatDate(submissionStore.currentSubmission.evaluation.created_at) }}</el-descriptions-item>
          </el-descriptions>
          <div class="comment-section" v-if="submissionStore.currentSubmission.evaluation.comment">
            <h4>评价 comment</h4>
            <el-card shadow="hover" class="comment-card">
              {{ submissionStore.currentSubmission.evaluation.comment }}
            </el-card>
          </div>
        </div>
        

        
        <div class="error-section" v-if="submissionStore.currentSubmission.error_message">
          <h3>错误信息</h3>
          <el-card shadow="hover" class="error-card" type="danger">
            {{ submissionStore.currentSubmission.error_message }}
          </el-card>
        </div>
        
        <!-- KPI评估报告显示区域 -->
        <div class="kpi-section" v-if="submissionStore.currentSubmission.kpi_html_file_url">
          <h3>KPI评估报告</h3>
          <el-card shadow="hover" class="kpi-card">
            <div class="kpi-content">
              <iframe :src="submissionStore.currentSubmission.kpi_html_file_url" frameborder="0" width="100%" height="600"></iframe>
            </div>
          </el-card>
        </div>
      </div>
      <el-skeleton :rows="8" animated v-else />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useSubmissionStore, useUserStore } from '../stores/index'
import { ElMessage, ElMessageBox } from 'element-plus'

const route = useRoute()
const router = useRouter()
const submissionStore = useSubmissionStore()
const userStore = useUserStore()

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleString()
}

const getStatusType = (status) => {
  switch (status) {
    case 'pending': return 'info'
    case 'running': return 'warning'
    case 'completed': return 'success'
    case 'failed': return 'danger'
    case 'withdrawn': return 'info'
    default: return ''
  }
}

const getStatusText = (status) => {
  switch (status) {
    case 'pending': return '待评测'
    case 'running': return '评测中'
    case 'completed': return '已完成'
    case 'failed': return '失败'
    case 'withdrawn': return '已撤回'
    default: return status
  }
}

const canWithdraw = (status) => {
  return status === 'pending' || status === 'running'
}

const downloadSubmission = (fileUrl) => {
  if (fileUrl) {
    window.open(fileUrl, '_blank')
  } else {
    ElMessage.error('文件URL无效')
  }
}

const withdrawSubmission = async (id) => {
  try {
    await ElMessageBox.confirm('确定要撤回该提交吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await submissionStore.withdrawSubmission(id)
    ElMessage.success('提交已成功撤回')
  } catch (error) {
    if (error === 'cancel') {
      return
    }
    ElMessage.error('撤回失败：' + (error.response?.data?.detail || '未知错误'))
  }
}

const openKpiReport = () => {
  if (submissionStore.currentSubmission.kpi_html_file_url) {
    window.open(submissionStore.currentSubmission.kpi_html_file_url, '_blank')
  } else {
    ElMessage.error('KPI评估报告URL无效')
  }
}

// 加载KPI评估报告内容
const loadKpiReport = async () => {
  if (submissionStore.currentSubmission.kpi_html_file_url) {
    try {
      const response = await fetch(submissionStore.currentSubmission.kpi_html_file_url)
      kpiHtmlContent.value = await response.text()
    } catch (error) {
      console.error('加载KPI评估报告失败:', error)
      ElMessage.error('加载KPI评估报告失败')
    }
  }
}

// 视频回放相关状态
const videoPlayer = ref(null)
const videoPlaying = ref(false)
const videoProgress = ref(0)
const videoDuration = ref(0)
const playbackSpeed = ref(1)

// 数据曲线回放相关状态
const chartContainer = ref(null)
const chart = ref(null)
const chartData = ref([])
const chartProgress = ref(0)
const chartPlaying = ref(false)
const chartSpeed = ref(1000) // 毫秒/帧
const chartTimer = ref(null)

// KPI评估报告相关
const kpiHtmlContent = ref('')





const fetchSubmissionDetail = async () => {
  try {
    await submissionStore.fetchSubmissionDetail(route.params.id)
    
    // 加载KPI评估报告
    await loadKpiReport()
  } catch (error) {
    ElMessage.error('获取提交详情失败')
    router.push('/submissions')
  }
}

// 组件卸载时清理
const cleanup = () => {
  // 清理代码
}

// 监听路由变化，在组件卸载前清理资源
watch(() => route.params.id, (newId, oldId) => {
  if (oldId) {
    cleanup()
  }
  fetchSubmissionDetail()
})

// 组件挂载时初始化
onMounted(() => {
  fetchSubmissionDetail()
})
</script>

<style scoped>
.submission-detail-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 20px;
  font-weight: bold;
}

.submission-detail {
  margin-top: 20px;
}

.submission-info {
  margin-bottom: 30px;
}

.submission-actions {
  margin-top: 20px;
  display: flex;
  gap: 10px;
}

.evaluation-section {
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #ebeef5;
}

.comment-section {
  margin-top: 20px;
}

.comment-card {
  background-color: #f5f7fa;
}

.error-section {
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #ebeef5;
}

.error-card {
  background-color: #fef0f0;
  color: #f56c6c;
}

/* 结果回放样式 */
.replay-section {
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #ebeef5;
}

.replay-section h3 {
  margin-bottom: 20px;
  font-size: 18px;
  font-weight: bold;
}

.replay-section h4 {
  margin: 0 0 15px 0;
  font-size: 16px;
  font-weight: 600;
}

.video-replay,
.data-replay {
  margin-bottom: 25px;
}

.replay-card {
  margin-top: 10px;
  padding: 15px;
}

/* 视频回放样式 */
.replay-video {
  width: 100%;
  height: auto;
  max-height: 500px;
  border-radius: 8px;
  margin-bottom: 15px;
}

/* 按钮样式优化 */
:deep(.el-button) {
  border-radius: 6px;
}

/* 选择器样式优化 */
:deep(.el-select) {
  width: auto;
}

/* KPI评估报告样式 */
.kpi-section {
  margin-top: 30px;
  padding-top: 20px;
  border-top: 1px solid #ebeef5;
}

.kpi-card {
  margin-top: 10px;
  padding: 20px;
  background-color: #f9f9f9;
}

.kpi-content {
  width: 100%;
  min-height: 400px;
  overflow-x: auto;
}

.kpi-content iframe {
  width: 100%;
  height: 100%;
  min-height: 400px;
  border: none;
}
</style>