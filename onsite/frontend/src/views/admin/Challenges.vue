<template>
  <div class="admin-challenges-container">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>赛题管理</span>
          <div>
            <el-button type="primary" @click="showAddChallengeDialog">添加赛题</el-button>
            <el-button type="warning" @click="clearChallenges">清除全部</el-button>
          </div>
        </div>
      </template>
      <el-table :data="challenges" style="width: 100%" v-loading="loading">
        <el-table-column prop="id" label="赛题ID" width="90" fixed="left" />
        <el-table-column prop="title" label="标题" />
        <el-table-column prop="creator" label="创建者" width="120" />
        <el-table-column prop="type" label="类型" width="100">
          <template #default="scope">
            <el-tag type="info">
              {{ scope.row.type === 'perception' ? '感知' : scope.row.type === 'planning' ? '规控' : '综合' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="difficulty" label="难度" width="100">
          <template #default="scope">
            <el-tag :type="getDifficultyType(scope.row.difficulty)">
              {{ scope.row.difficulty }}卷
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="is_active" label="状态">
          <template #default="scope">
            <el-tag :type="scope.row.is_active ? 'success' : 'info'">
              {{ scope.row.is_active ? '激活' : '已关闭' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="deadline" label="截止时间" width="180" :formatter="formatDate" />
        <el-table-column label="文件" width="180">
          <template #default="scope">
            <el-link v-if="scope.row.file_url" :href="scope.row.file_url" target="_blank">
              {{ scope.row.file_url.split('/').pop() }}
            </el-link>
            <span v-else>无文件</span>
          </template>
        </el-table-column>
        <el-table-column label="外部链接" width="200">
          <template #default="scope">
            <el-link v-if="scope.row.external_link" :href="scope.row.external_link" target="_blank">
              查看链接
            </el-link>
            <span v-else>无链接</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button type="primary" size="small" @click="showEditChallengeDialog(scope.row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteChallenge(scope.row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <div class="pagination-container">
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
    <!-- 添加/编辑赛题对话框 -->
    <el-dialog
      v-model="dialog.visible"
      title="赛题信息"
      width="600px"
    >
      <el-form ref="challengeFormRef" :model="dialog.form" label-width="100px" :rules="formRules">
        <el-form-item label="标题" prop="title">
          <el-input v-model="dialog.form.title" placeholder="请输入赛题标题" />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input v-model="dialog.form.description" type="textarea" placeholder="请输入赛题描述" rows="4" />
        </el-form-item>
        <el-form-item label="赛题类型" prop="type">
          <el-select v-model="dialog.form.type" placeholder="请选择赛题类型">
            <el-option label="感知" value="perception" />
            <el-option label="规控" value="planning" />
            <el-option label="综合" value="comprehensive" />
          </el-select>
        </el-form-item>
        <el-form-item label="难度" prop="difficulty">
          <el-select v-model="dialog.form.difficulty" placeholder="请选择难度">
            <el-option label="A卷" value="A" />
            <el-option label="B卷" value="B" />
            <el-option label="C卷" value="C" />
          </el-select>
        </el-form-item>
        <el-form-item label="截止时间" prop="deadline">
          <el-date-picker
            v-model="dialog.form.deadline"
            type="datetime"
            placeholder="选择截止时间"
            style="width: 100%"
            :required="true"
          />
        </el-form-item>
        <el-form-item label="是否激活" prop="is_active">
          <el-switch v-model="dialog.form.is_active" />
        </el-form-item>
        <el-form-item label="外部链接" prop="external_link">
          <el-input v-model="dialog.form.external_link" placeholder="请输入外部链接（可选）" />
        </el-form-item>
        <el-form-item label="赛题文件" prop="file">
          <el-upload
            ref="uploadRef"
            :auto-upload="false"
            :on-change="handleFileChange"
            :file-list="fileList"
            accept=".zip,.pdf,.docx"
            action="#"
          >
            <el-button type="primary">选择文件</el-button>
          </el-upload>
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialog.visible = false">取消</el-button>
          <el-button type="primary" @click="saveChallenge" :loading="dialog.loading">保存</el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore, api } from '../../stores/index'

const userStore = useUserStore()
const loading = ref(false)
const challenges = ref([])
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

// 使用reactive对象管理对话框状态
const dialog = reactive({
  visible: false,
  loading: false,
  challenge: {},
  form: {
    title: '',
    description: '',
    type: 'perception',
    difficulty: 'A',
    is_active: true,
    deadline: null,
    file: null,
    external_link: ''
  }
})

const uploadRef = ref(null)
const fileList = ref([])
const challengeFormRef = ref(null)

// 表单验证规则
const formRules = {
  title: [
    { required: true, message: '请输入赛题标题', trigger: 'blur' }
  ],
  description: [
    { required: true, message: '请输入赛题描述', trigger: 'blur' }
  ],
  type: [
    { required: true, message: '请选择赛题类型', trigger: 'change' }
  ],
  difficulty: [
    { required: true, message: '请选择难度', trigger: 'change' }
  ],
  deadline: [
    { required: true, message: '请选择截止时间', trigger: 'change' }
  ]
}

// 获取赛题列表
const fetchChallenges = async () => {
  loading.value = true
  try {
    const response = await api.get('challenges/', {
      params: {
        page: currentPage.value,
        page_size: pageSize.value
      }
    })
    if (Array.isArray(response.data)) {
      challenges.value = response.data
      total.value = response.data.length
    } else if (response.data.results) {
      challenges.value = Array.isArray(response.data.results) ? response.data.results : []
      total.value = Number(response.data.count) || 0
    } else {
      challenges.value = []
      total.value = 0
    }
  } catch (error) {
    ElMessage.error('获取赛题列表失败')
    console.error('获取赛题列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleSizeChange = (size) => {
  pageSize.value = size
  currentPage.value = 1
  fetchChallenges()
}

const handleCurrentChange = (current) => {
  currentPage.value = current
  fetchChallenges()
}

const clearChallenges = async () => {
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限执行清空操作，请检查您是否为管理员')
    return
  }
  
  if (challenges.value.length === 0) {
    ElMessage.info('列表已为空')
    return
  }
  
  try {
    await api.delete('challenges/clear/')
    ElMessage.success('列表已清空')
    fetchChallenges()
  } catch (error) {
    ElMessage.error('清空列表失败')
    console.error('清空列表失败:', error)
  }
}

const formatDate = (row, column) => {
  const date = new Date(row[column.property])
  return date.toLocaleString()
}

const getDifficultyType = (difficulty) => {
  switch (difficulty) {
    case 'A': return 'success'
    case 'B': return 'warning'
    case 'C': return 'danger'
    default: return ''
  }
}

const handleFileChange = (file, currentFiles) => {
  console.log('Selected file:', file)
  console.log('Current files list:', currentFiles)
  dialog.form.file = file.raw
  // 更新文件列表，使用Element Plus返回的文件列表
  fileList.value = currentFiles
}

const showAddChallengeDialog = () => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限创建赛题，请检查您是否为管理员')
    return
  }
  
  // 重置表单
  dialog.form = {
    title: '',
    description: '',
    type: 'perception',
    difficulty: 'A',
    is_active: true,
    deadline: '',
    file: null,
    external_link: ''
  }
  dialog.challenge = {}
  fileList.value = []
  dialog.visible = true
}

const showEditChallengeDialog = (challenge) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限编辑赛题，请检查您是否为管理员')
    return
  }
  
  // 赋值赛题信息到对话框数据
  dialog.challenge = { ...challenge }
  
  // 直接赋值表单数据，确保正确显示
  dialog.form = {
    title: challenge.title,
    description: challenge.description,
    type: challenge.type,
    difficulty: challenge.difficulty,
    is_active: challenge.is_active,
    deadline: new Date(challenge.deadline),
    file: null,
    external_link: challenge.external_link || ''
  }
  
  fileList.value = []
  dialog.visible = true
}

const saveChallenge = async () => {
  // 表单验证
  if (!challengeFormRef.value) return
  
  try {
    await challengeFormRef.value.validate()
    
    // 文件现在是可选的，不再强制要求
    if (!dialog.challenge.id && fileList.value.length > 0) {
      console.log('File selected:', fileList.value[0].name)
      console.log('File raw:', fileList.value[0].raw)
    }
    
    dialog.loading = true
    
    const formData = new FormData()
    formData.append('title', dialog.form.title)
    formData.append('description', dialog.form.description)
    formData.append('type', dialog.form.type)
    formData.append('difficulty', dialog.form.difficulty)
    formData.append('is_active', dialog.form.is_active)
    if (dialog.form.external_link) {
      formData.append('external_link', dialog.form.external_link)
    }
    if (dialog.form.deadline) {
      formData.append('deadline', new Date(dialog.form.deadline).toISOString())
      console.log('Deadline:', new Date(dialog.form.deadline).toISOString())
    } else {
      ElMessage.error('请选择截止时间')
      return
    }
    // 处理文件上传，使用fileList.value[0].raw
    if (fileList.value.length > 0) {
      formData.append('file', fileList.value[0].raw)
      console.log('Uploading file:', fileList.value[0].name)
      console.log('File size:', fileList.value[0].size)
      console.log('File type:', fileList.value[0].type)
    }
    console.log('FormData has external_link:', formData.has('external_link'))
    
    if (dialog.challenge.id) {
      // 编辑赛题
      console.log('Editing challenge, sending request...')
      await api.put(`challenges/${dialog.challenge.id}/`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      ElMessage.success('赛题编辑成功')
    } else {
      // 添加赛题
      console.log('Adding new challenge, sending request...')
      console.log('FormData keys:', [...formData.keys()])
      console.log('FormData has file:', formData.has('file'))
      console.log('FormData has title:', formData.has('title'))
      console.log('FormData has description:', formData.has('description'))
      console.log('FormData has difficulty:', formData.has('difficulty'))
      console.log('FormData has is_active:', formData.has('is_active'))
      console.log('FormData has deadline:', formData.has('deadline'))
      
      try {
        const response = await api.post('challenges/', formData, {
          headers: {
            'Content-Type': 'multipart/form-data'
          }
        })
        console.log('Challenge added successfully, response:', response)
        ElMessage.success('赛题添加成功')
      } catch (error) {
        console.error('ERROR in adding challenge:', error)
        if (error.response) {
          console.error('Response data:', error.response.data)
          console.error('Response status:', error.response.status)
          console.error('Response headers:', error.response.headers)
          // 显示详细的错误信息
          if (error.response.status === 403) {
            ElMessage.error('赛题添加失败: 您没有权限创建赛题，请检查您是否为管理员')
          } else {
            ElMessage.error(`赛题添加失败: ${JSON.stringify(error.response.data)}`)
          }
        } else if (error.request) {
          console.error('Request was made but no response:', error.request)
          ElMessage.error('赛题添加失败: 服务器未响应')
        } else {
          console.error('Error setting up request:', error.message)
          ElMessage.error(`赛题添加失败: ${error.message}`)
        }
        return
      }
    }
    
    dialog.visible = false
    await fetchChallenges() // 刷新赛题列表
  } catch (error) {
    if (error.name !== 'ValidateError') {
      console.error('Unexpected error:', error)
      ElMessage.error(dialog.challenge.id ? '赛题编辑失败' : '赛题添加失败')
    }
  } finally {
    dialog.loading = false
  }
}

const deleteChallenge = async (id) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限删除赛题，请检查您是否为管理员')
    return
  }
  
  try {
    await api.delete(`challenges/${id}/`)
    ElMessage.success('赛题删除成功')
    await fetchChallenges() // 刷新赛题列表
  } catch (error) {
    ElMessage.error('赛题删除失败')
    console.error('删除赛题失败:', error)
  }
}

// 组件挂载时获取赛题列表
onMounted(() => {
  fetchChallenges()
})
</script>

<style scoped>
.admin-challenges-container {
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

.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>