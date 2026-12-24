<template>
  <div class="admin-submissions-container">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>提交管理</span>
          <div>
            <el-button type="success" @click="exportToExcel">导出Excel</el-button>
            <el-button type="warning" @click="clearSubmissions">清理列表</el-button>
          </div>
        </div>
      </template>
      <el-table :data="submissions" style="width: 100%" v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="user" label="提交者" />
        <el-table-column prop="challenge" label="赛题" />
        <el-table-column prop="status" label="状态">
          <template #default="scope">
            <el-tag :type="getStatusType(scope.row.status)">
              {{ getStatusText(scope.row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="评测进度" width="200" v-if="hasRunningSubmissions">
          <template #default="scope">
            <div v-if="scope.row.status === 'running'">
              <el-progress 
                :percentage="scope.row.evaluation_progress || 0" 
                :status="scope.row.evaluation_progress === 100 ? 'success' : ''"
              />
              <div v-if="scope.row.evaluation_stage" class="evaluation-stage">
                {{ scope.row.evaluation_stage }}
              </div>
            </div>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column label="评测消息" min-width="200" v-if="hasRunningSubmissions">
          <template #default="scope">
            <span v-if="scope.row.evaluation_message">{{ scope.row.evaluation_message }}</span>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="score" label="得分" width="100">
          <template #default="scope">{{ scope.row.score === null ? '-' : formatMetric(scope.row.score) }}</template>
        </el-table-column>
        <el-table-column prop="execution_time" label="执行时间(秒)" width="120" />
        <el-table-column prop="memory_usage" label="内存使用(MB)" width="120" />
        <el-table-column prop="created_at" label="提交时间" width="180" :formatter="formatDate" />
        <el-table-column label="操作" min-width="500" fixed="right">
          <template #default="scope">
            <el-button type="primary" size="small" @click="showSubmissionDetail(scope.row.id)">详情</el-button>
            <el-button type="info" size="small" @click="downloadAlgorithm(scope.row)">下载算法</el-button>
            <template v-if="scope.row.status === 'reviewing'">
              <el-button type="success" size="small" @click="approveSubmission(scope.row)">通过</el-button>
              <el-button type="danger" size="small" @click="rejectSubmission(scope.row)">拒绝</el-button>
            </template>
            <template v-else-if="scope.row.status === 'running'">
              <el-button type="info" size="small" @click="showRenderServerLogs(scope.row)">旧任务日志</el-button>
              <el-button type="danger" size="small" @click="stopEvaluation(scope.row)">停止评测</el-button>
            </template>
            <template v-else-if="scope.row.status !== 'staged'">
              <el-button type="success" size="small" @click="openWebsiteScoreDialog(scope.row)">网站评分</el-button>
            </template>
          </template>
        </el-table-column>
      </el-table>
      
      <!-- 分页组件 -->
      <div class="pagination-container" v-if="total > 0">
        <el-pagination
          v-model:current-page="currentPage"
          v-model:page-size="pageSize"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next, jumper"
          :total="total"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </el-card>

    <el-card shadow="hover" class="logs-card" v-if="selectedSubmission">
      <template #header>
        <div class="card-header">
          <span>RenderServer 交互信息 - 提交 #{{ selectedSubmission.id }}</span>
          <el-button size="small" @click="clearLogs">清空日志</el-button>
        </div>
      </template>
      <div class="logs-container">
        <el-timeline>
          <el-timeline-item
            v-for="(log, index) in renderServerLogs"
            :key="index"
            :timestamp="log.timestamp"
            :type="log.type"
          >
            <div class="log-item">
              <div class="log-message">{{ log.message }}</div>
              <div v-if="log.details" class="log-details">
                <pre>{{ JSON.stringify(log.details, null, 2) }}</pre>
              </div>
            </div>
          </el-timeline-item>
        </el-timeline>
        <el-empty v-if="renderServerLogs.length === 0" description="暂无交互信息" />
      </div>
    </el-card>

    <el-dialog
      v-model="websiteScoreDialogVisible"
      :title="`网站分段评分 - 提交 #${websiteScoreSubmission?.id || ''}`"
      width="980px"
      destroy-on-close
      @closed="resetWebsiteScoreDialog"
    >
      <el-form label-position="top">
        <el-form-item label="EchoSim 完整结果目录">
          <el-input
            v-model="websiteScoreDirectory"
            placeholder="例如：D:\EchoSim\data\project\...\Results\...\run_id"
            clearable
          />
        </el-form-item>
        <el-button type="primary" :loading="websiteScoreLoading" @click="previewWebsiteScore">
          执行评分
        </el-button>
      </el-form>

      <template v-if="websiteScorePreview">
        <el-alert
          class="preview-alert"
          :title="`网站成绩 ${websiteScorePreview.website_score_text}（${scoreCompletenessText(websiteScorePreview.score_completeness)}）`"
          :type="websiteScorePreview.score_completeness === 'complete' ? 'success' : 'warning'"
          :closable="false"
          show-icon
        />

        <el-descriptions :column="3" border>
          <el-descriptions-item label="评分规则">{{ websiteScorePreview.rule_version }}</el-descriptions-item>
          <el-descriptions-item label="运行状态">{{ websiteScorePreview.execution_status }}</el-descriptions-item>
          <el-descriptions-item label="完整性">{{ scoreCompletenessText(websiteScorePreview.score_completeness) }}</el-descriptions-item>
          <el-descriptions-item label="网站成绩">{{ websiteScorePreview.website_score_text }}</el-descriptions-item>
          <el-descriptions-item label="未舍入成绩">{{ formatMetric(websiteScorePreview.website_score_unrounded, 9) }}</el-descriptions-item>
          <el-descriptions-item label="完成路段">{{ websiteScorePreview.completed_segment_count }} / {{ websiteScorePreview.segment_count }}</el-descriptions-item>
          <el-descriptions-item label="有效帧数">{{ websiteScorePreview.frame_count }}</el-descriptions-item>
          <el-descriptions-item label="仿真用时">{{ formatMetric(websiteScorePreview.simulation_used_time_sec) }} s</el-descriptions-item>
          <el-descriptions-item label="安全总扣分">{{ formatMetric(websiteScorePreview.total_safety_penalty) }}</el-descriptions-item>
          <el-descriptions-item label="速度来源" :span="3">{{ websiteScorePreview.speed_source }}</el-descriptions-item>
        </el-descriptions>

        <el-alert
          v-for="warning in websiteScorePreview.warnings"
          :key="warning"
          class="result-note"
          :title="warning"
          type="warning"
          :closable="false"
        />

        <el-table class="segment-table" :data="websiteScorePreview.segments" size="small" max-height="360">
          <el-table-column prop="segment" label="段" width="55" />
          <el-table-column label="状态" width="90">
            <template #default="scope">{{ segmentStatusText(scope.row.status) }}</template>
          </el-table-column>
          <el-table-column label="进度 P" width="90">
            <template #default="scope">{{ formatMetric(scope.row.progress, 6) }}</template>
          </el-table-column>
          <el-table-column label="用时(s)" width="90">
            <template #default="scope">{{ formatMetric(scope.row.used_time_sec) }}</template>
          </el-table-column>
          <el-table-column label="轨迹(m)" width="100">
            <template #default="scope">{{ formatMetric(scope.row.actual_path_length_m) }}</template>
          </el-table-column>
          <el-table-column label="均速(m/s)" width="105">
            <template #default="scope">{{ formatMetric(scope.row.average_speed_mps) }}</template>
          </el-table-column>
          <el-table-column label="基础分" width="90">
            <template #default="scope">{{ formatMetric(scope.row.base_score) }}</template>
          </el-table-column>
          <el-table-column label="扣分" width="75">
            <template #default="scope">{{ formatMetric(scope.row.safety_penalty) }}</template>
          </el-table-column>
          <el-table-column label="路段得分" min-width="100">
            <template #default="scope">{{ formatMetric(scope.row.segment_score) }}</template>
          </el-table-column>
        </el-table>

        <div class="confirmation-panel">
          <el-form label-position="top">
            <el-form-item label="再次输入待发布的三位小数网站成绩">
              <el-input-number v-model="websiteScoreConfirmedValue" :precision="3" :controls="false" />
            </el-form-item>
            <el-checkbox v-model="websiteScoreConfirmed">
              我已核对提交、任务契约、分段明细和网站成绩
            </el-checkbox>
            <el-checkbox
              v-if="websiteScorePreview.requires_replacement_confirmation"
              v-model="websiteScoreReplaceExisting"
            >该提交已有成绩，我确认覆盖原成绩 {{ websiteScorePreview.existing_score }}</el-checkbox>
          </el-form>
        </div>
      </template>

      <template #footer>
        <el-button @click="websiteScoreDialogVisible = false">取消</el-button>
        <el-button
          type="success"
          :disabled="!canCommitWebsiteScore"
          :loading="websiteScoreCommitLoading"
          @click="commitWebsiteScore"
        >确认发布网站成绩</el-button>
      </template>
    </el-dialog>

  </div>
</template>

<script setup>
import { ref, reactive, onMounted, onUnmounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useUserStore, api } from '../../stores/index'
import * as XLSX from 'xlsx'

const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)
const submissions = ref([])
const refreshInterval = ref(null)
const selectedSubmission = ref(null)
const renderServerLogs = ref([])
const allLogs = ref({})
const websiteScoreDialogVisible = ref(false)
const websiteScoreSubmission = ref(null)
const websiteScoreDirectory = ref('')
const websiteScorePreview = ref(null)
const websiteScoreLoading = ref(false)
const websiteScoreCommitLoading = ref(false)
const websiteScoreConfirmedValue = ref(null)
const websiteScoreConfirmed = ref(false)
const websiteScoreReplaceExisting = ref(false)

// 分页相关
const currentPage = ref(1)
const pageSize = ref(20)
const total = ref(0)

const formatDate = (row, column) => {
  const date = new Date(row[column.property])
  return date.toLocaleString()
}

// 检查是否有正在运行的提交
const hasRunningSubmissions = computed(() => {
  return submissions.value.some(sub => sub.status === 'running')
})

const canCommitWebsiteScore = computed(() => {
  const preview = websiteScorePreview.value
  if (!preview?.publication_allowed || !websiteScoreConfirmed.value) return false
  if (websiteScoreConfirmedValue.value === null) return false
  if (preview.requires_replacement_confirmation && !websiteScoreReplaceExisting.value) return false
  return true
})

const getStatusType = (status) => {
  switch (status) {
    case 'staged': return 'info'
    case 'reviewing': return 'info'
    case 'pending': return 'info'
    case 'running': return 'warning'
    case 'completed': return 'success'
    case 'failed': return 'danger'
    default: return ''
  }
}

const getStatusText = (status) => {
  switch (status) {
    case 'staged': return '暂存'
    case 'reviewing': return '待审核'
    case 'pending': return '待评测'
    case 'running': return '评测中'
    case 'completed': return '已完成'
    case 'failed': return '失败'
    default: return status
  }
}

// 开始自动刷新
const startAutoRefresh = () => {
  if (refreshInterval.value) {
    clearInterval(refreshInterval.value)
  }
  refreshInterval.value = setInterval(() => {
    fetchSubmissions()
  }, 5000) // 每5秒刷新一次
}

// 停止自动刷新
const stopAutoRefresh = () => {
  if (refreshInterval.value) {
    clearInterval(refreshInterval.value)
    refreshInterval.value = null
  }
}

// 添加RenderServer交互日志
const addRenderServerLog = (submissionId, message, type = 'primary', details = null) => {
  const log = {
    timestamp: new Date().toLocaleString(),
    message,
    type,
    details
  }
  
  if (!allLogs.value[submissionId]) {
    allLogs.value[submissionId] = []
  }
  
  allLogs.value[submissionId].push(log)
  
  // 如果当前选中的是这个提交，更新显示的日志
  if (selectedSubmission.value && selectedSubmission.value.id === submissionId) {
    renderServerLogs.value = allLogs.value[submissionId]
  }
}

// 显示RenderServer日志
const showRenderServerLogs = (submission) => {
  selectedSubmission.value = submission
  if (allLogs.value[submission.id]) {
    renderServerLogs.value = allLogs.value[submission.id]
  } else {
    renderServerLogs.value = []
    // 添加初始日志
    addRenderServerLog(submission.id, '已选中提交，开始监控', 'info')
  }
}

// 清空日志
const clearLogs = () => {
  if (selectedSubmission.value) {
    allLogs.value[selectedSubmission.value.id] = []
    renderServerLogs.value = []
    addRenderServerLog(selectedSubmission.value.id, '日志已清空', 'info')
  }
}

// 获取提交列表
const fetchSubmissions = async () => {
  loading.value = true
  try {
    const response = await api.get('submissions/', {
      params: {
        page: currentPage.value,
        page_size: pageSize.value
      }
    })
    const oldSubmissions = JSON.parse(JSON.stringify(submissions.value))
    submissions.value = response.data.items
    total.value = response.data.total
    
    // 检查并记录提交状态变化
    submissions.value.forEach(submission => {
      const oldSubmission = oldSubmissions.find(old => old.id === submission.id)
      
      // 如果有旧数据，检查状态变化
      if (oldSubmission) {
        // 状态变化
        if (oldSubmission.status !== submission.status) {
          const statusMap = {
            'pending': '待评测',
            'running': '评测中',
            'completed': '已完成',
            'failed': '失败',
            'reviewing': '待审核'
          }
          addRenderServerLog(
            submission.id,
            `状态变更: ${statusMap[oldSubmission.status]} -> ${statusMap[submission.status]}`,
            submission.status === 'completed' ? 'success' : submission.status === 'failed' ? 'danger' : 'warning'
          )
        }
        
        // 进度变化
        if (oldSubmission.evaluation_progress !== submission.evaluation_progress) {
          addRenderServerLog(
            submission.id,
            `评测进度: ${oldSubmission.evaluation_progress || 0}% -> ${submission.evaluation_progress || 0}%`,
            'primary',
            {
              stage: submission.evaluation_stage,
              message: submission.evaluation_message
            }
          )
        }
        
        // 消息变化
        if (oldSubmission.evaluation_message !== submission.evaluation_message && submission.evaluation_message) {
          addRenderServerLog(
            submission.id,
            submission.evaluation_message,
            'info'
          )
        }
      }
    })
    
    // 始终保持自动刷新，确保新提交能及时显示
    if (!refreshInterval.value) {
      startAutoRefresh()
    }
  } catch (error) {
    ElMessage.error('获取提交列表失败')
    console.error('获取提交列表失败:', error)
  } finally {
    loading.value = false
  }
}

// 分页处理
const handleSizeChange = (size) => {
  pageSize.value = size
  currentPage.value = 1
  fetchSubmissions()
}

const handleCurrentChange = (current) => {
  currentPage.value = current
  fetchSubmissions()
}

const showSubmissionDetail = (id) => {
  router.push(`/submission/${id}`)
}

const downloadAlgorithm = (submission) => {
  const url = submission.file_url || submission.file
  if (!url) {
    ElMessage.warning('该提交没有可下载的算法文件')
    return
  }
  window.open(url, '_blank')
}

const formatMetric = (value, digits = 3) => {
  if (value === null || value === undefined || Number.isNaN(Number(value))) return '-'
  return Number(value).toFixed(digits)
}
const scoreCompletenessText = (value) => value === 'complete' ? '完整成绩' : '部分成绩'
const segmentStatusText = (value) => ({
  completed: '已完成',
  partial: '部分完成',
  not_started: '未开始'
}[value] || value)

const resetWebsiteScoreDialog = () => {
  websiteScoreSubmission.value = null
  websiteScoreDirectory.value = ''
  websiteScorePreview.value = null
  websiteScoreConfirmedValue.value = null
  websiteScoreConfirmed.value = false
  websiteScoreReplaceExisting.value = false
}

const openWebsiteScoreDialog = (submission) => {
  resetWebsiteScoreDialog()
  websiteScoreSubmission.value = submission
  websiteScoreDialogVisible.value = true
}

const previewWebsiteScore = async () => {
  if (!websiteScoreDirectory.value.trim()) {
    ElMessage.warning('请输入完整结果目录')
    return
  }
  websiteScoreLoading.value = true
  websiteScorePreview.value = null
  websiteScoreConfirmedValue.value = null
  websiteScoreConfirmed.value = false
  websiteScoreReplaceExisting.value = false
  try {
    const response = await api.post(
      `submissions/${websiteScoreSubmission.value.id}/website-score-preview/`,
      { result_directory: websiteScoreDirectory.value }
    )
    websiteScorePreview.value = response.data
    ElMessage.success('网站评分计算完成')
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '网站评分失败')
  } finally {
    websiteScoreLoading.value = false
  }
}

const commitWebsiteScore = async () => {
  websiteScoreCommitLoading.value = true
  try {
    const response = await api.post(
      `submissions/${websiteScoreSubmission.value.id}/website-score-commit/`,
      {
        result_directory: websiteScoreDirectory.value,
        preview_fingerprint: websiteScorePreview.value.source_fingerprint,
        confirmed: websiteScoreConfirmed.value,
        confirmed_score: websiteScoreConfirmedValue.value,
        replace_existing_score: websiteScoreReplaceExisting.value
      }
    )
    ElMessage.success(response.data.detail || '网站成绩已发布')
    websiteScoreDialogVisible.value = false
    await fetchSubmissions()
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '网站成绩发布失败')
  } finally {
    websiteScoreCommitLoading.value = false
  }
}

const runEvaluation = async (submission) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限执行评测，请检查您是否为管理员')
    return
  }
  
  // 自动选中该提交并显示日志
  showRenderServerLogs(submission)
  
  try {
    addRenderServerLog(submission.id, '正在提交评测任务到RenderServer...', 'primary')
    
    // 更新提交状态为运行中
    submission.status = 'running'
    // 调用评测API，设置更长的超时时间（5分钟）
    await api.post(`submissions/${submission.id}/evaluate/`, {}, {
      timeout: 300000
    })
    
    addRenderServerLog(submission.id, '评测任务已成功提交到RenderServer', 'success')
    ElMessage.success('评测任务已提交')
    
    // 刷新提交列表
    await fetchSubmissions()
  } catch (error) {
    addRenderServerLog(submission.id, `评测任务提交失败: ${error.message || '未知错误'}`, 'danger', error)
    ElMessage.error('评测任务提交失败')
    console.error('提交评测任务失败:', error)
    // 恢复原状态
    submission.status = 'pending'
  }
}

const stopEvaluation = async (submission) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限停止评测，请检查您是否为管理员')
    return
  }
  
  // 确认停止评测
  await ElMessageBox.confirm(
    '确定要停止该提交的评测吗？此操作不可撤销。',
    '确认停止评测',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  )
  
  // 自动选中该提交并显示日志
  showRenderServerLogs(submission)
  
  try {
    addRenderServerLog(submission.id, '正在停止评测任务...', 'primary')
    
    // 调用停止评测API
    await api.post(`submissions/${submission.id}/stop/`)
    
    addRenderServerLog(submission.id, '评测任务已成功停止', 'success')
    ElMessage.success('评测已停止')
    
    // 刷新提交列表
    await fetchSubmissions()
  } catch (error) {
    if (error !== 'cancel') {
      addRenderServerLog(submission.id, `停止评测失败: ${error.response?.data?.detail || error.message || '未知错误'}`, 'danger', error)
      ElMessage.error('停止评测失败: ' + (error.response?.data?.detail || '未知错误'))
      console.error('停止评测失败:', error)
    }
  }
}

const approveSubmission = async (submission) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限审核提交，请检查您是否为管理员')
    return
  }
  
  try {
    // 更新提交状态为审核中
    submission.status = 'pending'
    // 调用审核通过API
    await api.post(`submissions/${submission.id}/approve/`)
    ElMessage.success('提交已审核通过')
    // 刷新提交列表
    await fetchSubmissions()
  } catch (error) {
    ElMessage.error('审核通过失败')
    console.error('审核通过失败:', error)
    // 恢复原状态
    submission.status = 'reviewing'
  }
}

const rejectSubmission = async (submission) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限审核提交，请检查您是否为管理员')
    return
  }
  
  try {
    // 更新提交状态为失败
    submission.status = 'failed'
    // 调用审核拒绝API
    await api.post(`submissions/${submission.id}/reject/`)
    ElMessage.success('提交已审核拒绝')
    // 刷新提交列表
    await fetchSubmissions()
  } catch (error) {
    ElMessage.error('审核拒绝失败')
    console.error('审核拒绝失败:', error)
    // 恢复原状态
    submission.status = 'reviewing'
  }
}

const batchEvaluatePendingSubmissions = async () => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限执行评测，请检查您是否为管理员')
    return
  }
  
  // 过滤出所有待评测的提交
  const pendingSubmissions = submissions.value.filter(submission => submission.status === 'pending')
  
  if (pendingSubmissions.length === 0) {
    ElMessage.info('没有待评测的提交')
    return
  }
  
  // 选中第一个待评测的提交来显示日志
  if (pendingSubmissions.length > 0) {
    showRenderServerLogs(pendingSubmissions[0])
    addRenderServerLog(pendingSubmissions[0].id, `开始批量评测 ${pendingSubmissions.length} 个提交`, 'warning')
  }
  
  try {
    // 显示处理中的消息
    ElMessage.info(`开始批量评测${pendingSubmissions.length}个提交，请稍候...`)
    
    // 调用批量评测API
    const response = await api.post('submissions/batch-evaluate/')
    
    // 记录批量评测的结果
    if (pendingSubmissions.length > 0) {
      addRenderServerLog(
        pendingSubmissions[0].id,
        `批量评测任务已提交: ${response.data.detail}`,
        'success',
        response.data.results
      )
    }
    
    // 显示处理结果
    ElMessage.success(response.data.detail)
    
    // 刷新提交列表
    await fetchSubmissions()
  } catch (error) {
    // 记录错误
    if (pendingSubmissions.length > 0) {
      addRenderServerLog(
        pendingSubmissions[0].id,
        `批量评测任务提交失败: ${error.message || '未知错误'}`,
        'danger',
        error
      )
    }
    ElMessage.error('批量评测任务提交失败')
    console.error('批量评测任务失败:', error)
  }
}

const exportToExcel = async () => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限执行导出操作，请检查您是否为管理员')
    return
  }
  
  if (submissions.value.length === 0) {
    ElMessage.info('没有数据可导出')
    return
  }
  
  try {
    // 准备导出数据
    const exportData = submissions.value.map(submission => {
      return {
        'ID': submission.id,
        '提交者': submission.user,
        '赛题': submission.challenge,
        '状态': submission.status === 'pending' ? '待评测' : submission.status === 'running' ? '评测中' : submission.status === 'completed' ? '已完成' : '失败',
        '得分': submission.score || 0,
        '执行时间(秒)': submission.execution_time || 0,
        '内存使用(MB)': submission.memory_usage || 0,
        '提交时间': new Date(submission.created_at).toLocaleString()
      }
    })
    
    // 创建工作簿
    const ws = XLSX.utils.json_to_sheet(exportData)
    const wb = XLSX.utils.book_new()
    XLSX.utils.book_append_sheet(wb, ws, '提交列表')
    
    // 生成文件名
    const fileName = `submissions_${new Date().toISOString().slice(0, 10)}.xlsx`
    
    // 下载文件
    XLSX.writeFile(wb, fileName)
    
    ElMessage.success('Excel导出成功')
  } catch (error) {
    console.error('导出Excel失败:', error)
    ElMessage.error('导出Excel失败')
  }
}

const clearSubmissions = async () => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限执行清理操作，请检查您是否为管理员')
    return
  }
  
  if (submissions.value.length === 0) {
    ElMessage.info('列表已为空')
    return
  }
  
  try {
    // 调用清理API
    await api.delete('submissions/clear/')
    
    // 清空本地列表
    submissions.value = []
    total.value = 0
    
    // 清空日志
    selectedSubmission.value = null
    renderServerLogs.value = []
    allLogs.value = {}
    
    ElMessage.success('列表已清理')
  } catch (error) {
    console.error('清理列表失败:', error)
    ElMessage.error('清理列表失败')
  }
}

// 组件挂载时获取提交列表并启动自动刷新
onMounted(() => {
  fetchSubmissions()
  startAutoRefresh()
})

// 组件卸载时清理定时器
onUnmounted(() => {
  stopAutoRefresh()
})
</script>

<style scoped>
.admin-submissions-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 18px;
  font-weight: bold;
}

.card-header > div {
  display: flex;
  gap: 10px;
}

.preview-alert,
.result-note,
.files-collapse,
.confirmation-panel,
.segment-table {
  margin-top: 16px;
}

.confirmation-panel {
  padding: 16px;
  border: 1px solid #dcdfe6;
  border-radius: 6px;
  background: #fafafa;
}

.confirmation-panel :deep(.el-checkbox) {
  display: flex;
  margin: 8px 0;
  white-space: normal;
}

.confirmation-note {
  margin-top: 14px;
}

.evaluation-stage {
  margin-top: 4px;
  font-size: 12px;
  color: #909399;
}

.logs-card {
  margin-top: 20px;
}

.logs-container {
  max-height: 400px;
  overflow-y: auto;
  padding: 10px 0;
}

.log-item {
  padding: 8px 0;
}

.log-message {
  font-weight: 500;
  margin-bottom: 4px;
}

.log-details {
  background-color: #f5f7fa;
  border-radius: 4px;
  padding: 8px;
  margin-top: 8px;
  font-size: 12px;
}

.log-details pre {
  margin: 0;
  white-space: pre-wrap;
  word-wrap: break-word;
  color: #606266;
}

:deep(.el-timeline-item__timestamp) {
  color: #909399;
  font-size: 12px;
}

:deep(.el-timeline-item__tail) {
  left: 7px;
}

:deep(.el-timeline-item__dot) {
  left: 3px;
}

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>
