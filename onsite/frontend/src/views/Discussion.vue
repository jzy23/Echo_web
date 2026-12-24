<template>
  <div class="discussion">
    <div class="container-fluid">
      <main class="tech-main">
        <div class="discussion-section">
          <h2 class="tech-title">算法竞赛交流</h2>
          <div class="discussion-subtitle">分享经验，交流心得</div>
          
          <!-- 留言表单 -->
          <el-card shadow="hover" class="discussion-card">
            <template #header>
              <div class="card-header">
                <el-icon class="card-icon"><ChatDotRound /></el-icon>
                <span>发表留言</span>
              </div>
            </template>
            <div v-if="userStore.user" class="comment-form">
              <el-input
                v-model="newComment.content"
                type="textarea"
                :rows="4"
                placeholder="请输入您的留言内容..."
                maxlength="500"
                show-word-limit
              ></el-input>
              <div class="form-actions">
                <el-button type="primary" @click="submitComment" :loading="submitting">
                  发表留言
                </el-button>
              </div>
            </div>
            <div v-else class="login-prompt">
              <el-empty
                description="请先登录后发表留言"
                :image-size="120"
              >
                <template #description>
                  <p>请先登录后发表留言</p>
                </template>
                <el-button type="primary" @click="navigateToLogin">去登录</el-button>
              </el-empty>
            </div>
          </el-card>
          
          <!-- 留言列表 -->
          <h3 class="section-title">留言列表</h3>
          <el-card shadow="hover" class="discussion-card" v-for="comment in comments" :key="comment.id">
            <div class="comment-header">
              <div class="comment-user">
                <el-avatar :size="40" :src="comment.avatar || defaultAvatar">{{ comment.username.charAt(0).toUpperCase() }}</el-avatar>
                <div class="user-info">
                  <div class="username">{{ comment.username }}</div>
                  <div class="comment-time">{{ formatDate(comment.created_at) }}</div>
                </div>
              </div>
              <div class="comment-status" v-if="comment.status === 'pending'">
                <el-tag size="small" type="warning">审核中</el-tag>
              </div>
              <div class="comment-status" v-else-if="comment.status === 'rejected'">
                <el-tag size="small" type="danger">已拒绝</el-tag>
              </div>
            </div>
            <div class="comment-content">{{ comment.content }}</div>
          </el-card>
          
          <!-- 分页 -->
          <div class="pagination">
            <el-pagination
              v-model:current-page="currentPage"
              v-model:page-size="pageSize"
              :page-sizes="[10, 20, 50]"
              layout="total, sizes, prev, pager, next, jumper"
              :total="total"
              @size-change="handleSizeChange"
              @current-change="handleCurrentChange"
            />
          </div>
        </div>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/index'
import { api } from '../stores/index'
import { ElMessage, ElMessageBox } from 'element-plus'
import { ChatDotRound } from '@element-plus/icons-vue'

const router = useRouter()
const userStore = useUserStore()

const comments = ref([])
const currentPage = ref(1)
const pageSize = ref(10)
const total = ref(0)
const submitting = ref(false)
const newComment = ref({ content: '' })
const defaultAvatar = 'https://cube.elemecdn.com/3/7c/3ea6beec64369c2642b92c6726f1epng.png'

const fetchComments = async () => {
  try {
    const response = await api.get('comments/', {
      params: {
        page: currentPage.value,
        page_size: pageSize.value
      }
    })
    console.log('获取留言成功', response.data)
    console.log('data类型:', typeof response.data)
    console.log('data是否是数组:', Array.isArray(response.data))
    // 检查data是否是数组
    if (Array.isArray(response.data)) {
      // 如果data是数组，直接使用
      comments.value = response.data
      total.value = response.data.length
    } else if (response.data.results) {
      // 如果data有results字段，使用results
      comments.value = Array.isArray(response.data.results) ? response.data.results : []
      total.value = Number(response.data.count) || 0
    } else {
      // 其他情况，使用空数组
      comments.value = []
      total.value = 0
    }
  } catch (error) {
    console.error('获取留言失败:', error)
    ElMessage.error('获取留言失败')
  }
}

const submitComment = async () => {
  if (!newComment.value.content.trim()) {
    ElMessage.warning('请输入留言内容')
    return
  }
  
  submitting.value = true
  try {
    const response = await api.post('comments/', {
      content: newComment.value.content
    })
    ElMessage.success('留言提交成功，等待审核')
    newComment.value.content = ''
    // 重新获取留言列表
    await fetchComments()
  } catch (error) {
    console.error('提交留言失败:', error)
    ElMessage.error('提交留言失败')
  } finally {
    submitting.value = false
  }
}

const handleSizeChange = (size) => {
  pageSize.value = size
  fetchComments()
}

const handleCurrentChange = (current) => {
  currentPage.value = current
  fetchComments()
}

const navigateToLogin = () => {
  router.push('/login')
}

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleString()
}

onMounted(() => {
  fetchComments()
})
</script>

<style scoped>
.discussion {
  min-height: 100vh;
  background: linear-gradient(135deg, #f0f7ff 0%, #ffffff 100%);
  color: #2c3e50;
  position: relative;
  overflow: visible;
  min-width: 1200px;
}

.discussion-section {
  background: rgba(255, 255, 255, 0.98);
  padding: 50px;
  border-radius: 12px;
  margin-bottom: 40px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  border: 1px solid rgba(22, 93, 255, 0.1);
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

.discussion-subtitle {
  color: #64748b;
  font-size: 16px;
  margin-bottom: 30px;
  font-weight: 500;
}

.discussion-card {
  margin-bottom: 20px;
  border: 1px solid rgba(22, 93, 255, 0.1);
  border-radius: 12px;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
  transition: all 0.3s ease;
}

.discussion-card:hover {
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

.comment-form {
  padding: 20px;
}

.form-actions {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}

.login-prompt {
  padding: 40px;
  text-align: center;
}

.comment-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.comment-user {
  display: flex;
  align-items: center;
  gap: 15px;
}

.user-info {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.username {
  font-weight: 600;
  color: #2c3e50;
}

.comment-time {
  font-size: 12px;
  color: #a0aec0;
}

.comment-content {
  line-height: 1.6;
  color: #2c3e50;
  padding: 10px 0;
  border-top: 1px solid rgba(66, 153, 225, 0.1);
  padding-top: 15px;
}

.pagination {
  margin-top: 30px;
  display: flex;
  justify-content: center;
}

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
</style>
