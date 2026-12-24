<template>
  <div class="submissions-container">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>提交记录</span>
        </div>
      </template>
      <el-table :data="submissionStore.submissions" style="width: 100%" v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="challenge" label="赛题" />
        <el-table-column prop="created_at" label="提交时间" width="180" :formatter="formatDate" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="scope">
            <el-tag :type="getStatusType(scope.row.status)">
              {{ getStatusText(scope.row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="score" label="得分" width="100">
          <template #default="scope">{{ formatScore(scope.row.score) }}</template>
        </el-table-column>
        <el-table-column prop="execution_time" label="执行时间(秒)" width="120" />
        <el-table-column prop="memory_usage" label="内存使用(MB)" width="120" />
        <el-table-column label="操作" width="350">
          <template #default="scope">
            <el-button type="primary" size="small" @click="$router.push(`/submission/${scope.row.id}`)">详情</el-button>
            <el-button size="small" @click="downloadSubmission(scope.row.file_url)">下载</el-button>
            <!-- 仅对暂存状态的提交显示修改按钮 -->
            <el-button type="warning" size="small" @click="editStagedSubmission(scope.row)" v-if="scope.row.status === 'staged'">修改</el-button>
            <!-- 显示评估按钮（仅管理员） -->
            <el-button type="success" size="small" @click="evaluateSubmission(scope.row)" v-if="scope.row.status !== 'running' && (userStore.user?.role === 'admin' || userStore.user?.is_superuser)">评估</el-button>
          </template>
        </el-table-column>
      </el-table>
      <el-empty v-if="submissionStore.submissions.length === 0 && !loading" description="暂无提交记录" />
    </el-card>
    
    <!-- 修改暂存提交对话框 -->
    <el-dialog
      v-model="editDialogVisible"
      title="修改提交"
      width="600px"
    >
      <el-form ref="editFormRef" :model="editForm" label-width="100px">
        <el-form-item label="赛题" prop="challenge">
          <el-select v-model="editForm.challenge" placeholder="请选择赛题" disabled>
            <el-option
              v-for="challenge in availableChallenges"
              :key="challenge.id"
              :label="challenge.title"
              :value="challenge.id"
            >
              <span class="challenge-option">
                <span>{{ challenge.title }}</span>
              </span>
            </el-option>
          </el-select>
        </el-form-item>
        <el-form-item label="选择文件" prop="file">
          <el-upload
            ref="editUploadRef"
            :auto-upload="false"
            :on-change="handleEditFileChange"
            :file-list="editFileList"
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
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="updateStagedSubmission" :loading="updating">保存修改</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useSubmissionStore, useChallengeStore, useUserStore } from '../stores/index'
import { ElMessage } from 'element-plus'

const submissionStore = useSubmissionStore()
const challengeStore = useChallengeStore()
const userStore = useUserStore()
const loading = ref(false)

// 编辑对话框相关变量
const editDialogVisible = ref(false)
const editFormRef = ref(null)
const editUploadRef = ref(null)
const editForm = ref({
  id: null,
  challenge: '',
  file: null
})
const editFileList = ref([])
const updating = ref(false)

// 可用赛题数据
const availableChallenges = ref([
  // 这里可以从challengeStore获取，暂时使用模拟数据
  {
    id: 1,
    title: '地外车基础导航'
  },
  {
    id: 2,
    title: '地外车复杂地形穿越'
  },
  {
    id: 3,
    title: '地外车自主探测'
  }
])

const formatDate = (row, column) => {
  const date = new Date(row[column.property])
  return date.toLocaleString()
}

const formatScore = (value) => value === null || value === undefined ? '-' : Number(value).toFixed(3)

const getStatusType = (status) => {
  switch (status) {
    case 'staged': return 'info'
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
    case 'staged': return '暂存'
    case 'pending': return '待评测'
    case 'running': return '评测中'
    case 'completed': return '已完成'
    case 'failed': return '失败'
    case 'withdrawn': return '已撤回'
    default: return status
  }
}

const downloadSubmission = (fileUrl) => {
  if (fileUrl) {
    window.open(fileUrl, '_blank')
  } else {
    ElMessage.error('文件URL无效')
  }
}

// 手动启动评估
const evaluateSubmission = async (submission) => {
  // 检查用户是否为管理员或超级用户
  if (!userStore.user || (userStore.user.role !== 'admin' && !userStore.user.is_superuser)) {
    ElMessage.error('您没有权限执行评测，请检查您是否为管理员')
    return
  }
  
  try {
    const result = await submissionStore.evaluateSubmission(submission.id)
    ElMessage.success('评估已开始')
    // 刷新提交列表
    await fetchSubmissions()
  } catch (error) {
    console.error('评估失败:', error)
    ElMessage.error('评估失败：' + (error.response?.data?.detail || error.message || '未知错误'))
  }
}

// 打开编辑对话框
const editStagedSubmission = (submission) => {
  // 赋值提交信息到编辑表单
  editForm.value = {
    id: submission.id,
    challenge: submission.challenge,
    file: null
  }
  editFileList.value = []
  editDialogVisible.value = true
}

// 处理编辑文件选择
const handleEditFileChange = (file, currentFiles) => {
  editForm.value.file = file.raw
  // 更新文件列表，确保只有一个文件
  editFileList.value = [file]
}

// 更新暂存提交
const updateStagedSubmission = async () => {
  // 表单验证
  if (!editForm.value.file) {
    ElMessage.error('请选择要提交的文件')
    return
  }
  
  updating.value = true
  try {
    // 直接传递包含id、challenge、file和status属性的对象给updateSubmission方法
    const result = await submissionStore.updateSubmission({
      id: editForm.value.id,
      challenge: editForm.value.challenge,
      file: editForm.value.file,
      status: 'staged'
    })
    console.log('更新暂存成功结果:', result)
    ElMessage.success('更新暂存成功')
    editDialogVisible.value = false
    
    // 刷新提交列表
    await fetchSubmissions()
  } catch (error) {
    console.error('更新暂存失败:', error)
    console.error('错误响应:', error.response)
    console.error('错误状态:', error.response?.status)
    console.error('错误数据:', error.response?.data)
    console.error('错误消息:', error.message)
    ElMessage.error('更新暂存失败：' + (error.response?.data?.detail || error.message || '未知错误'))
  } finally {
    updating.value = false
  }
}

const fetchSubmissions = async () => {
  loading.value = true
  try {
    await submissionStore.fetchSubmissions()
  } catch (error) {
    ElMessage.error('获取提交记录失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchSubmissions()
})
</script>

<style scoped>
.submissions-container {
  padding: 20px;
}

.card-header {
  font-size: 20px;
  font-weight: bold;
}
</style>
