<template>
  <div class="admin-users-container">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>用户管理</span>
          <div>
            <el-button type="primary" @click="showAddUserDialog">添加用户</el-button>
            <el-button type="warning" @click="clearUsers">清除全部</el-button>
          </div>
        </div>
      </template>
      <el-table :data="users" style="width: 100%" v-loading="loading">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" width="120" />
        <el-table-column prop="email" label="邮箱" width="180" />
        <el-table-column prop="team_name" label="队伍名称" min-width="120" />
        <el-table-column prop="organization" label="学校/单位" min-width="150" />
        <el-table-column prop="instructors" label="指导教师" min-width="150" show-overflow-tooltip />
        <el-table-column prop="role" label="角色" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.role === 'admin' ? 'warning' : 'success'">
              {{ scope.row.role === 'admin' ? '管理员' : '普通用户' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180" :formatter="formatDate" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="showEditUserDialog(row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteUser(row.id)">删除</el-button>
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
    <!-- 添加/编辑用户对话框 -->
    <el-dialog
      v-model="dialog.visible"
      title="用户信息"
      width="600px"
    >
      <el-form ref="userFormRef" :model="dialog.form" label-width="120px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="dialog.form.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="dialog.form.email" placeholder="请输入邮箱" type="email" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="dialog.form.password" placeholder="请输入密码（不修改请留空）" type="password" show-password />
        </el-form-item>
        <el-form-item label="角色" prop="role">
          <el-select v-model="dialog.form.role" placeholder="请选择角色">
            <el-option label="普通用户" value="user" />
            <el-option label="管理员" value="admin" />
          </el-select>
        </el-form-item>
        <el-divider content-position="left">参赛信息</el-divider>
        <el-form-item label="参赛队伍名称" prop="team_name">
          <el-input v-model="dialog.form.team_name" placeholder="请输入参赛队伍名称" />
        </el-form-item>
        <el-form-item label="学校/单位" prop="organization">
          <el-input v-model="dialog.form.organization" placeholder="请输入学校/组织/单位名称" />
        </el-form-item>
        <el-form-item label="指导教师" prop="instructors">
          <el-input v-model="dialog.form.instructors" type="textarea" :rows="2" placeholder="请输入指导老师列表，多个用逗号分隔" />
        </el-form-item>
      </el-form>
      <template #footer>
        <span class="dialog-footer">
          <el-button @click="dialog.visible = false">取消</el-button>
          <el-button type="primary" @click="saveUser" :loading="dialog.loading">保存</el-button>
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
const users = ref([])
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

// 使用reactive对象管理对话框状态
const dialog = reactive({
  visible: false,
  loading: false,
  user: {},
  form: {
    username: '',
    email: '',
    password: '',
    role: 'user',
    team_name: '',
    organization: '',
    instructors: ''
  }
})

const userFormRef = ref(null)

// 获取用户列表
const fetchUsers = async () => {
  loading.value = true
  try {
    const response = await api.get('users/', {
      params: {
        page: currentPage.value,
        page_size: pageSize.value
      }
    })
    if (Array.isArray(response.data)) {
      users.value = response.data
      total.value = response.data.length
    } else if (response.data.results) {
      users.value = Array.isArray(response.data.results) ? response.data.results : []
      total.value = Number(response.data.count) || 0
    } else {
      users.value = []
      total.value = 0
    }
  } catch (error) {
    ElMessage.error('获取用户列表失败')
    console.error('获取用户列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleSizeChange = (size) => {
  pageSize.value = size
  currentPage.value = 1
  fetchUsers()
}

const handleCurrentChange = (current) => {
  currentPage.value = current
  fetchUsers()
}

const clearUsers = async () => {
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限执行清空操作，请检查您是否为管理员')
    return
  }
  
  if (users.value.length === 0) {
    ElMessage.info('列表已为空')
    return
  }
  
  try {
    await api.delete('users/clear/')
    ElMessage.success('列表已清空')
    fetchUsers()
  } catch (error) {
    ElMessage.error('清空列表失败')
    console.error('清空列表失败:', error)
  }
}

const formatDate = (row, column) => {
  const date = new Date(row[column.property])
  return date.toLocaleString()
}

const showAddUserDialog = () => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限创建用户，请检查您是否为管理员')
    return
  }
  
  // 重置表单
  dialog.form = {
    username: '',
    email: '',
    password: '',
    role: 'user',
    team_name: '',
    organization: '',
    instructors: ''
  }
  dialog.user = {}
  dialog.visible = true
}

const showEditUserDialog = (user) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限编辑用户，请检查您是否为管理员')
    return
  }
  
  // 赋值用户信息到对话框数据
  dialog.user = { ...user }
  
  // 直接赋值表单数据，确保正确显示
  dialog.form = {
    username: user.username,
    email: user.email,
    password: '', // 编辑时密码可以为空
    role: user.role,
    team_name: user.team_name || '',
    organization: user.organization || '',
    instructors: user.instructors || ''
  }
  
  dialog.visible = true
}

const saveUser = async () => {
  dialog.loading = true
  try {
    if (dialog.user.id) {
      // 编辑用户
      const updateData = {
        username: dialog.form.username,
        email: dialog.form.email,
        role: dialog.form.role,
        team_name: dialog.form.team_name,
        organization: dialog.form.organization,
        instructors: dialog.form.instructors
      }
      // 如果提供了密码，则更新密码
      if (dialog.form.password) {
        updateData.password = dialog.form.password
      }
      await api.patch(`users/${dialog.user.id}/`, updateData)
      ElMessage.success('用户编辑成功')
    } else {
      // 添加用户
      await api.post('users/', dialog.form)
      ElMessage.success('用户添加成功')
    }
    dialog.visible = false
    await fetchUsers() // 刷新用户列表
  } catch (error) {
    ElMessage.error(dialog.user.id ? '用户编辑失败' : '用户添加失败')
    console.error(dialog.user.id ? '编辑用户失败:' : '添加用户失败:', error)
    // 打印详细错误信息，帮助调试
    if (error.response) {
      console.error('错误响应数据:', error.response.data)
      console.error('错误响应状态:', error.response.status)
    }
  } finally {
    dialog.loading = false
  }
}

const deleteUser = async (id) => {
  // 检查当前用户是否为管理员或超级用户
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限删除用户，请检查您是否为管理员')
    return
  }
  
  try {
    await api.delete(`users/${id}/`)
    ElMessage.success('用户删除成功')
    await fetchUsers() // 刷新用户列表
  } catch (error) {
    ElMessage.error('用户删除失败')
    console.error('删除用户失败:', error)
  }
}

// 组件挂载时获取用户列表
onMounted(() => {
  fetchUsers()
})
</script>

<style scoped>
.admin-users-container {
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