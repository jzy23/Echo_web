<template>
  <div class="challenge-detail-container">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <div class="challenge-title-block">
            <span class="challenge-id">赛题ID：{{ challengeStore.currentChallenge?.id }}</span>
            <span>{{ challengeStore.currentChallenge?.title }}</span>
          </div>
          <div class="challenge-tags">
            <el-tag type="info">
              {{ challengeStore.currentChallenge?.type === 'perception' ? '感知' : challengeStore.currentChallenge?.type === 'planning' ? '规控' : '综合' }}
            </el-tag>
            <el-tag :type="getDifficultyType(challengeStore.currentChallenge?.difficulty)">
              {{ challengeStore.currentChallenge?.difficulty }}卷
            </el-tag>
          </div>
        </div>
      </template>
      <div v-if="challengeStore.currentChallenge" class="challenge-detail">
        <div class="challenge-info">
          <h3>赛题描述</h3>
          <p>{{ challengeStore.currentChallenge.description }}</p>
          <h3>基本信息</h3>
          <el-descriptions :column="2" border>
            <el-descriptions-item label="赛题ID">{{ challengeStore.currentChallenge.id }}</el-descriptions-item>
            <el-descriptions-item label="创建者">{{ challengeStore.currentChallenge.creator }}</el-descriptions-item>
            <el-descriptions-item label="创建时间">{{ formatDate(challengeStore.currentChallenge.created_at) }}</el-descriptions-item>
            <el-descriptions-item label="赛题类型">{{ challengeStore.currentChallenge.type === 'perception' ? '感知' : challengeStore.currentChallenge.type === 'planning' ? '规控' : '综合' }}</el-descriptions-item>
            <el-descriptions-item label="难度">{{ challengeStore.currentChallenge.difficulty }}卷</el-descriptions-item>
            <el-descriptions-item label="截止时间">{{ formatDate(challengeStore.currentChallenge.deadline) }}</el-descriptions-item>
            <el-descriptions-item label="状态">{{ challengeStore.currentChallenge.is_active ? '激活' : '已关闭' }}</el-descriptions-item>
          </el-descriptions>
          <div class="challenge-actions">
            <el-button type="primary" @click="downloadChallenge(challengeStore.currentChallenge.file_url)">下载赛题文件</el-button>
            <el-button v-if="challengeStore.currentChallenge.external_link" @click="openExternalLink(challengeStore.currentChallenge.external_link)">打开外部链接</el-button>
          </div>
        </div>
        <!-- 只有当前赛题（未截止）才显示提交算法部分 -->
        <div v-if="isCurrentChallenge" class="submission-section">
          <h3>提交算法</h3>
          <!-- 登录用户才能提交算法 -->
          <div v-if="userStore.user" class="submission-form">
            <el-form ref="submissionForm" :model="submissionForm" label-width="100px" :rules="formRules">
              <el-form-item label="选择文件" prop="file">
                <el-upload
                  ref="uploadRef"
                  :auto-upload="false"
                  :on-change="handleFileChange"
                  :file-list="fileList"
                  accept=".zip,.py,.cpp,.c,.java"
                  action="#"
                >
                  <el-button type="primary">选择文件</el-button>
                  <template #tip>
                    <div class="el-upload__tip">
                      支持上传 .zip, .py, .cpp, .c, .java 格式的文件
                    </div>
                  </template>
                </el-upload>
              </el-form-item>
              <el-form-item>
                <el-button type="primary" @click="submitSubmission" :loading="loading">提交</el-button>
                <el-button @click="clearFile">取消</el-button>
              </el-form-item>
            </el-form>
          </div>
          <!-- 未登录用户显示登录提示 -->
          <div v-else class="login-prompt">
            <el-alert
              title="请先登录"
              type="warning"
              description="只有登录用户才能提交算法，请先登录后再尝试提交。"
              :closable="false"
              show-icon
            >
              <template #default>
                <el-button type="primary" @click="router.push('/login')">去登录</el-button>
              </template>
            </el-alert>
          </div>
        </div>
        <!-- 历届赛题显示提示信息 -->
        <div v-else class="past-challenge-info">
          <el-alert
            title="该赛题已截止"
            type="info"
            description="您可以查看赛题详情和下载赛题文件，但无法提交算法。"
            :closable="false"
            show-icon
          >
          </el-alert>
        </div>
      </div>
      <el-skeleton :rows="8" animated v-else />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, watch, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore, useChallengeStore, useSubmissionStore } from '../stores/index'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()
const challengeStore = useChallengeStore()
const submissionStore = useSubmissionStore()
const loading = ref(false)
const uploadRef = ref(null)
const fileList = ref([])
const submissionForm = ref({
  file: null
})

// 表单验证规则
const formRules = {
  file: [
    { required: true, message: '请选择要提交的结果文件', trigger: 'change' }
  ]
}

// 判断是否为当前赛题（未截止）
const isCurrentChallenge = computed(() => {
  if (!challengeStore.currentChallenge) return false
  const now = new Date()
  const deadline = new Date(challengeStore.currentChallenge.deadline)
  return deadline > now
})

const getDifficultyType = (difficulty) => {
  switch (difficulty) {
    case 'A': return 'success'
    case 'B': return 'warning'
    case 'C': return 'danger'
    default: return ''
  }
}

const openExternalLink = (url) => {
  window.open(url, '_blank')
  ElMessage.success('正在打开外部链接')
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleString()
}

const downloadChallenge = (fileUrl) => {
  if (fileUrl) {
    challengeStore.downloadChallengeFile(fileUrl)
  } else {
    ElMessage.error('文件URL无效')
  }
}

const handleFileChange = (file, currentFiles) => {
  submissionForm.value.file = file.raw
  // 更新文件列表，确保只有一个文件
  fileList.value = [file]
}

const clearFile = () => {
  fileList.value = []
  submissionForm.value.file = null
  if (uploadRef.value) {
    uploadRef.value.clearFiles()
  }
}

const submitSubmission = async () => {
  // 检查登录状态
  if (!userStore.user) {
    ElMessage.error('请先登录后再提交算法')
    router.push('/login')
    return
  }

  // 表单验证
  if (!submissionForm.value.file) {
    ElMessage.error('请选择要提交的结果文件')
    return
  }

  loading.value = true
  try {
    const formData = new FormData()
    formData.append('challenge', route.params.id)
    formData.append('file', submissionForm.value.file)
    
    await submissionStore.submitAlgorithm(formData)
    ElMessage.success('提交成功，请等待评测')
    clearFile()
    router.push('/submissions')
  } catch (error) {
    ElMessage.error('提交失败：' + (error.response?.data?.detail || '未知错误'))
  } finally {
    loading.value = false
  }
}

const fetchChallengeDetail = async () => {
  try {
    await challengeStore.fetchChallengeDetail(route.params.id)
  } catch (error) {
    ElMessage.error('获取赛题详情失败')
    router.push('/challenges')
  }
}

onMounted(() => {
  fetchChallengeDetail()
})

watch(() => route.params.id, (newId) => {
  fetchChallengeDetail()
})
</script>

<style scoped>
.challenge-detail-container {
  padding: 20px;
  background: linear-gradient(135deg, #1a202c 0%, #2d3748 50%, #4a5568 100%);
  min-height: 100vh;
  color: #e2e8f0;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 24px;
  font-weight: bold;
  padding: 15px 20px;
  background: rgba(45, 55, 72, 0.8);
  border: 1px solid rgba(66, 153, 225, 0.2);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
  backdrop-filter: blur(10px);
}

.challenge-tags {
  display: flex;
  gap: 8px;
  align-items: center;
}

.card-header span {
  color: #4299e1;
}

.challenge-title-block {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.challenge-id {
  color: #90cdf4 !important;
  font-size: 13px;
  font-weight: 600;
  background: rgba(66, 153, 225, 0.14);
  border: 1px solid rgba(66, 153, 225, 0.28);
  border-radius: 999px;
  padding: 2px 10px;
  width: fit-content;
}

.challenge-detail {
  margin-top: 20px;
  background: rgba(45, 55, 72, 0.8);
  border: 1px solid rgba(66, 153, 225, 0.2);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
  backdrop-filter: blur(10px);
  padding: 20px;
}

.challenge-info {
  margin-bottom: 30px;
}

.challenge-info h3 {
  margin-top: 20px;
  margin-bottom: 15px;
  color: #4299e1;
  font-size: 20px;
  font-weight: 600;
}

.challenge-info p {
  line-height: 1.8;
  color: #cbd5e0;
  margin-bottom: 20px;
}

.challenge-actions {
  margin-top: 30px;
  margin-bottom: 40px;
}

.challenge-actions .el-button {
  background: linear-gradient(135deg, #4299e1 0%, #3182ce 100%);
  border: none;
  border-radius: 6px;
  font-weight: 600;
  padding: 10px 30px;
  font-size: 16px;
  transition: all 0.3s ease;
}

.challenge-actions .el-button:hover {
  background: linear-gradient(135deg, #3182ce 0%, #2b6cb0 100%);
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(66, 153, 225, 0.4);
}

.submission-section {
  margin-top: 40px;
  padding-top: 30px;
  border-top: 1px solid rgba(66, 153, 225, 0.2);
}

.submission-section h3 {
  margin-bottom: 25px;
  color: #4299e1;
  font-size: 20px;
  font-weight: 600;
}

/* 表单样式 */
.el-form {
  background: rgba(66, 153, 225, 0.1);
  padding: 20px;
  border-radius: 8px;
  border: 1px solid rgba(66, 153, 225, 0.2);
}

.el-form-item__label {
  color: #a0aec0 !important;
  font-weight: 500;
}

.el-form-item__content {
  color: #cbd5e0 !important;
}

.el-upload {
  margin-bottom: 20px;
}

.el-upload .el-button {
  background: rgba(66, 153, 225, 0.2);
  border: 1px solid rgba(66, 153, 225, 0.4);
  color: #4299e1;
  border-radius: 6px;
  transition: all 0.3s ease;
}

.el-upload .el-button:hover {
  background: rgba(66, 153, 225, 0.3);
  border-color: rgba(66, 153, 225, 0.6);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(66, 153, 225, 0.3);
}

.el-upload__tip {
  color: #a0aec0 !important;
  margin-top: 10px;
}

/* 描述列表样式 */
:deep(.el-descriptions) {
  background: rgba(66, 153, 225, 0.1);
  border: 1px solid rgba(66, 153, 225, 0.2);
  border-radius: 8px;
}

:deep(.el-descriptions__header) {
  color: #4299e1 !important;
  font-weight: 600;
}

:deep(.el-descriptions__label) {
  color: #a0aec0 !important;
  font-weight: 500;
}

:deep(.el-descriptions__content) {
  color: #cbd5e0 !important;
}

:deep(.el-descriptions__border-inner) {
  border-color: rgba(66, 153, 225, 0.2) !important;
}

/* 骨架屏样式 */
:deep(.el-skeleton__item) {
  background: rgba(66, 153, 225, 0.1) !important;
}

:deep(.el-skeleton__text) {
  background: linear-gradient(90deg, rgba(66, 153, 225, 0.1) 25%, rgba(66, 153, 225, 0.2) 50%, rgba(66, 153, 225, 0.1) 75%) !important;
  background-size: 200% 100% !important;
}

/* 历届赛题提示信息样式 */
.past-challenge-info {
  margin-top: 40px;
  padding-top: 30px;
  border-top: 1px solid rgba(66, 153, 225, 0.2);
}

:deep(.el-alert) {
  background: rgba(66, 153, 225, 0.1);
  border: 1px solid rgba(66, 153, 225, 0.2);
  border-radius: 8px;
}

:deep(.el-alert__title) {
  color: #4299e1 !important;
  font-weight: 600;
}

:deep(.el-alert__description) {
  color: #cbd5e0 !important;
  line-height: 1.6;
}

:deep(.el-alert__icon) {
  color: #4299e1 !important;
}
</style>