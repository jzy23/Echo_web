<template>
  <div class="admin-comments-container">
    <el-card shadow="hover">
      <template #header>
        <div class="card-header">
          <span>留言管理</span>
          <div>
            <el-button type="primary" @click="refreshComments">
              <el-icon><Refresh /></el-icon> 刷新
            </el-button>
            <el-button type="warning" @click="clearComments">
              <el-icon><Delete /></el-icon> 清除全部
            </el-button>
          </div>
        </div>
      </template>
      
      <el-table :data="comments" style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="user" label="用户" width="150">
          <template #default="scope">
            {{ scope.row.user?.username }}
          </template>
        </el-table-column>
        <el-table-column prop="content" label="内容">
          <template #default="scope">
            {{ scope.row.content }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="120">
          <template #default="scope">
            <el-tag :type="getStatusType(scope.row.status)">
              {{ getStatusText(scope.row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180" />
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button 
              type="success" 
              size="small" 
              @click="approveComment(scope.row.id)"
              v-if="scope.row.status !== 'approved'"
            >
              批准
            </el-button>
            <el-button 
              type="danger" 
              size="small" 
              @click="rejectComment(scope.row.id)"
              v-if="scope.row.status !== 'rejected'"
            >
              拒绝
            </el-button>
            <el-button 
              type="info" 
              size="small" 
              @click="deleteComment(scope.row.id)"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
      <div v-if="comments.length === 0" class="empty-message">
        <el-empty description="暂无留言数据" />
      </div>
      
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
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useCommentsStore } from '../../stores/comments'
import { useUserStore } from '../../stores/index'
import { ElMessage } from 'element-plus'
import { Refresh, Delete } from '@element-plus/icons-vue'

const commentsStore = useCommentsStore()
const userStore = useUserStore()

const comments = ref([])
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)

const fetchComments = async () => {
  try {
    const data = await commentsStore.fetchComments({
      page: currentPage.value,
      page_size: pageSize.value
    })
    if (Array.isArray(data)) {
      comments.value = data
      total.value = data.length
    } else if (data.results) {
      comments.value = Array.isArray(data.results) ? data.results : []
      total.value = Number(data.count) || 0
    } else {
      comments.value = []
      total.value = 0
    }
  } catch (error) {
    console.error('获取留言列表失败', error)
    ElMessage.error('获取留言列表失败')
  }
}

const refreshComments = () => {
  fetchComments()
}

const handleSizeChange = (size) => {
  pageSize.value = size
  currentPage.value = 1
  fetchComments()
}

const handleCurrentChange = (current) => {
  currentPage.value = current
  fetchComments()
}

const getStatusType = (status) => {
  switch (status) {
    case 'pending': return 'warning'
    case 'approved': return 'success'
    case 'rejected': return 'danger'
    default: return ''
  }
}

const getStatusText = (status) => {
  switch (status) {
    case 'pending': return '待审核'
    case 'approved': return '已批准'
    case 'rejected': return '已拒绝'
    default: return status
  }
}

const approveComment = async (id) => {
  try {
    await commentsStore.updateCommentStatus(id, 'approved')
    ElMessage.success('留言已批准')
    fetchComments()
  } catch (error) {
    ElMessage.error('批准留言失败')
  }
}

const rejectComment = async (id) => {
  try {
    await commentsStore.updateCommentStatus(id, 'rejected')
    ElMessage.success('留言已拒绝')
    fetchComments()
  } catch (error) {
    ElMessage.error('拒绝留言失败')
  }
}

const deleteComment = async (id) => {
  try {
    await commentsStore.deleteComment(id)
    ElMessage.success('留言已删除')
    fetchComments()
  } catch (error) {
    ElMessage.error('删除留言失败')
  }
}

const clearComments = async () => {
  if (userStore.user && userStore.user.role !== 'admin' && !userStore.user.is_superuser) {
    ElMessage.error('您没有权限执行清空操作，请检查您是否为管理员')
    return
  }
  
  if (comments.value.length === 0) {
    ElMessage.info('列表已为空')
    return
  }
  
  try {
    await commentsStore.clearAllComments()
    ElMessage.success('列表已清空')
    fetchComments()
  } catch (error) {
    console.error('清空列表失败:', error)
    ElMessage.error('清空列表失败')
  }
}

onMounted(() => {
  fetchComments()
})
</script>

<style scoped>
.admin-comments-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 18px;
  font-weight: 600;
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