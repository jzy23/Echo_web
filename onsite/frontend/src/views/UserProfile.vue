<template>
  <div class="user-profile-container">
    <div class="container-fluid">
      <div class="profile-header">
        <h2 v-if="userStore.user">用户中心</h2>
        <h2 v-else>算法排名</h2>
      </div>
      <div class="profile-content">
        <aside class="profile-sidebar" v-if="userStore.user">
          <el-menu
            :default-active="activeMenu"
            class="profile-menu"
            @select="handleMenuSelect"
          >
            <el-menu-item index="profile">
              <template #icon>
                <el-icon><User /></el-icon>
              </template>
              <span>个人信息</span>
            </el-menu-item>
            <el-menu-item index="challenges">
              <template #icon>
                <el-icon><Document /></el-icon>
              </template>
              <span>我的赛题</span>
            </el-menu-item>
            <el-menu-item index="submissions">
              <template #icon>
                <el-icon><Upload /></el-icon>
              </template>
              <span>我的提交</span>
            </el-menu-item>
            <el-menu-item index="rankings">
              <template #icon>
                <el-icon><DataAnalysis /></el-icon>
              </template>
              <span>我的排名</span>
            </el-menu-item>
            <el-menu-item index="admin" v-if="userStore.user?.role === 'admin' || userStore.user?.is_superuser">
              <template #icon>
                <el-icon><Setting /></el-icon>
              </template>
              <span>后台管理</span>
            </el-menu-item>
            <el-menu-item index="logout" @click="handleLogout">
              <template #icon>
                <el-icon><SwitchButton /></el-icon>
              </template>
              <span>退出登录</span>
            </el-menu-item>
          </el-menu>
        </aside>
        <main class="profile-main" :class="{ 'full-width': !userStore.user }">
          <!-- 个人信息 -->
          <div v-if="activeMenu === 'profile' && userStore.user" class="profile-section">
            <el-card shadow="hover">
              <template #header>
                <div class="card-header">
                  <span>个人信息</span>
                  <el-button type="primary" @click="showEditProfileDialog">编辑</el-button>
                </div>
              </template>
              <el-descriptions :column="2" border>
                <el-descriptions-item label="用户名">{{ userStore.user?.username }}</el-descriptions-item>
                <el-descriptions-item label="邮箱">{{ userStore.user?.email }}</el-descriptions-item>
                <el-descriptions-item label="注册时间">{{ formatDate(userStore.user?.created_at) }}</el-descriptions-item>
                <el-descriptions-item label="角色">{{ userStore.user?.role === 'admin' ? '管理员' : '普通用户' }}</el-descriptions-item>
                <el-descriptions-item label="参赛队伍名称" :span="2">{{ userStore.user?.team_name || '-' }}</el-descriptions-item>
                <el-descriptions-item label="学校/单位" :span="2">{{ userStore.user?.organization || '-' }}</el-descriptions-item>
                <el-descriptions-item label="指导教师" :span="2">{{ userStore.user?.instructors || '-' }}</el-descriptions-item>
              </el-descriptions>
            </el-card>
          </div>

          <!-- 我的赛题 -->
          <div v-if="activeMenu === 'challenges' && userStore.user" class="profile-section">
            <el-card shadow="hover">
              <template #header>
                <div class="card-header">
                  <span>我的赛题</span>
                </div>
              </template>
              <el-row :gutter="20">
                <el-col :span="8" v-for="challenge in userChallenges" :key="challenge.id">
                  <el-card shadow="hover" class="challenge-card">
                    <template #header>
                      <div class="challenge-card-header">
                        <span>{{ challenge.title }}</span>
                        <div style="display: flex; gap: 8px;">
                          <el-tag size="small" :type="getDifficultyType(challenge.difficulty)">
                            {{ challenge.difficulty }}卷
                          </el-tag>
                          <el-tag size="small" type="info">
                            {{ getChallengeType(challenge.type) }}
                          </el-tag>
                        </div>
                      </div>
                    </template>
                    <div class="challenge-card-content">
                      <p>{{ challenge.description.substring(0, 100) }}...</p>
                      <div class="challenge-meta">
                        <el-text type="info" size="small">截止时间：{{ formatDate(challenge.deadline) }}</el-text>
                        <el-text v-if="challenge.external_link" type="success" size="small">
                          <a :href="challenge.external_link" target="_blank" style="color: #67c23a;">查看外部链接</a>
                        </el-text>
                      </div>
                      <div class="challenge-actions">
                        <el-button type="primary" size="small" @click="$router.push(`/challenge/${challenge.id}`)">详情</el-button>
                      </div>
                    </div>
                  </el-card>
                </el-col>
              </el-row>
              <el-empty v-if="userChallenges.length === 0" description="暂无参与的赛题" />
            </el-card>
          </div>

          <!-- 我的提交 -->
          <div v-if="activeMenu === 'submissions' && userStore.user" class="profile-section">
            <el-card shadow="hover">
              <template #header>
                <div class="card-header">
                  <span>我的提交</span>
                  <el-button type="primary" @click="showNewSubmissionDialog">新建提交</el-button>
                </div>
              </template>
              <el-table :data="userSubmissions" style="width: 100%" v-loading="loadingSubmissions">
                <el-table-column prop="challenge" label="赛题" width="200" />
                <el-table-column prop="created_at" label="提交时间" width="180">
                  <template #default="scope">
                    {{ formatDate(scope.row.created_at) }}
                  </template>
                </el-table-column>
                <el-table-column prop="status" label="状态" width="120">
                  <template #default="scope">
                    <el-tag :type="getStatusType(scope.row.status)">
                      {{ getStatusText(scope.row.status) }}
                    </el-tag>
                  </template>
                </el-table-column>
                <el-table-column prop="score" label="分数" width="80">
                  <template #default="scope">
                    {{ formatScore(scope.row.score) }}
                  </template>
                </el-table-column>
                <el-table-column label="运行时间" width="100">
                  <template #default="scope">
                    {{ scope.row.execution_time ? `${scope.row.execution_time}秒` : '-' }}
                  </template>
                </el-table-column>
                <el-table-column label="操作" width="320">
                  <template #default="scope">
                    <el-button type="primary" size="small" @click="$router.push(`/submission/${scope.row.id}`)">查看详情</el-button>
                    <!-- 只有暂存状态才能编辑和提交 -->
                    <template v-if="scope.row.status === 'staged'">
                      <el-button type="warning" size="small" @click="editSubmission(scope.row)">编辑</el-button>
                      <el-button type="success" size="small" @click="submitStagedSubmission(scope.row)">提交</el-button>
                    </template>
                    <el-button type="danger" size="small" @click="deleteSubmission(scope.row)">删除</el-button>
                  </template>
                </el-table-column>
              </el-table>
              <el-empty v-if="userSubmissions.length === 0 && !loadingSubmissions" description="暂无提交记录" />
            </el-card>
          </div>

          <!-- 我的排名 -->
          <div v-if="activeMenu === 'rankings'" class="profile-section">
            <el-card shadow="hover">
              <template #header>
                <div class="card-header">
                  <span v-if="userStore.user">我的排名</span>
                  <span v-else>算法排名</span>
                </div>
              </template>
              <el-card shadow="hover" class="rank-card" v-if="userStore.user">
                <div class="rank-info">
                  <div class="rank-number">#{{ getUserRank() }}</div>
                  <div class="rank-stats">
                    <div class="stat-item">
                      <span class="stat-label">总提交数</span>
                      <span class="stat-value">{{ userRanking.total_submissions || 0 }}</span>
                    </div>
                    <div class="stat-item">
                      <span class="stat-label">平均分数</span>
                      <span class="stat-value">{{ userRanking.average_score || 0 }}</span>
                    </div>
                    <div class="stat-item">
                      <span class="stat-label">最高分数</span>
                      <span class="stat-value">{{ userRanking.highest_score || 0 }}</span>
                    </div>
                    <div class="stat-item">
                      <span class="stat-label">最低分数</span>
                      <span class="stat-value">{{ userRanking.lowest_score || 0 }}</span>
                    </div>
                  </div>
                </div>
              </el-card>
              
              <!-- 综合排名 -->
              <h3 class="section-title">综合排名</h3>
              <el-table :data="finalRankings" style="width: 100%">
                <el-table-column prop="rank" label="排名" width="80" />
                <el-table-column prop="team_name" label="队伍名称" width="150" />
                <el-table-column prop="institution" label="学校/组织" width="180" />
                <el-table-column prop="mentors" label="指导教师" width="180">
                  <template #default="scope">
                    {{ scope.row.mentors && scope.row.mentors.length > 0 ? scope.row.mentors.join(', ') : '-' }}
                  </template>
                </el-table-column>
                <el-table-column prop="stage_a_score" label="A试卷得分" width="120">
                  <template #default="scope">{{ formatScore(scope.row.stage_a_score) }}</template>
                </el-table-column>
                <el-table-column prop="stage_b_score" label="B试卷得分" width="120">
                  <template #default="scope">{{ formatScore(scope.row.stage_b_score) }}</template>
                </el-table-column>
                <el-table-column prop="stage_c_score" label="C试卷得分" width="120">
                  <template #default="scope">{{ formatScore(scope.row.stage_c_score) }}</template>
                </el-table-column>
                <el-table-column prop="total_score" label="总得分" width="120">
                  <template #default="scope">{{ formatScore(scope.row.total_score) }}</template>
                </el-table-column>
              </el-table>
              <!-- 分页组件 -->
              <div class="pagination-container">
                <el-pagination
                  v-model:current-page="currentPage"
                  v-model:page-size="pageSize"
                  :page-sizes="[10, 20, 50, 100]"
                  layout="total, sizes, prev, pager, next, jumper"
                  :total="totalRankings"
                  @size-change="handleSizeChange"
                  @current-change="handleCurrentChange"
                />
              </div>
              
              <!-- 按赛题分组的排名 -->
              <h3 class="section-title">赛题排名</h3>
              <div v-for="challenge in challengeRankings" :key="challenge.challenge_id" class="challenge-ranking">
                <el-card shadow="hover" class="challenge-ranking-card">
                  <template #header>
                    <div class="card-header">
                      <span>{{ challenge.challenge_title }}</span>
                    </div>
                  </template>
                  <el-table :data="challenge.rankings" style="width: 100%">
                    <el-table-column prop="rank" label="排名" width="80" />
                    <el-table-column prop="team_name" label="队伍名称" width="150" />
                    <el-table-column prop="institution" label="学校/组织" width="180" />
                    <el-table-column prop="mentors" label="指导教师" width="180">
                      <template #default="scope">
                        {{ scope.row.mentors && scope.row.mentors.length > 0 ? scope.row.mentors.join(', ') : '-' }}
                      </template>
                    </el-table-column>
                    <el-table-column prop="submission_time" label="提交时间" width="180">
                      <template #default="scope">
                        {{ formatDate(scope.row.submission_time) }}
                      </template>
                    </el-table-column>
                    <el-table-column prop="run_time" label="运行时间(秒)" width="120" />
                    <el-table-column prop="score" label="得分" width="100">
                      <template #default="scope">{{ formatScore(scope.row.score) }}</template>
                    </el-table-column>
                  </el-table>
                  <!-- 赛题排名分页组件 -->
                  <div class="pagination-container">
                    <el-pagination
                      v-model:current-page="challengePage[challenge.challenge_id]"
                      v-model:page-size="challengePageSize[challenge.challenge_id]"
                      :page-sizes="[10, 20, 50, 100]"
                      layout="total, sizes, prev, pager, next, jumper"
                      :total="challengeTotal[challenge.challenge_id]"
                      @size-change="(size) => handleChallengeSizeChange(size, challenge.challenge_id)"
                      @current-change="(current) => handleChallengeCurrentChange(current, challenge.challenge_id)"
                    />
                  </div>
                </el-card>
              </div>
              
              <!-- 按试卷类型分组的排名 -->
              <h3 class="section-title">试卷排名</h3>
              <div v-for="(paperData, paperType) in paperRankings" :key="paperType" class="paper-ranking">
                <el-card shadow="hover" class="paper-ranking-card">
                  <template #header>
                    <div class="card-header">
                      <span>{{ paperType }}试卷排名</span>
                    </div>
                  </template>
                  <el-table :data="paperData.items" style="width: 100%">
                    <el-table-column prop="rank" label="排名" width="80" />
                    <el-table-column prop="team_name" label="队伍名称" width="150" />
                    <el-table-column prop="institution" label="学校/组织" width="180" />
                    <el-table-column prop="mentors" label="指导教师" width="180">
                      <template #default="scope">
                        {{ scope.row.mentors && scope.row.mentors.length > 0 ? scope.row.mentors.join(', ') : '-' }}
                      </template>
                    </el-table-column>
                    <el-table-column prop="score" label="得分" width="120">
                      <template #default="scope">{{ formatScore(scope.row.score) }}</template>
                    </el-table-column>
                  </el-table>
                  <!-- 试卷排名分页组件 -->
                  <div class="pagination-container">
                    <el-pagination
                      v-model:current-page="paperPage[paperType]"
                      v-model:page-size="paperPageSize[paperType]"
                      :page-sizes="[10, 20, 50, 100]"
                      layout="total, sizes, prev, pager, next, jumper"
                      :total="paperTotal[paperType]"
                      @size-change="(size) => handlePaperSizeChange(size, paperType)"
                      @current-change="(current) => handlePaperCurrentChange(current, paperType)"
                    />
                  </div>
                </el-card>
              </div>
            </el-card>
          </div>
        </main>
      </div>
    </div>
  </div>
  
  <!-- 编辑个人信息对话框 -->
  <el-dialog
    v-model="editProfileDialogVisible"
    title="编辑个人信息"
    width="600px"
  >
    <el-form ref="profileFormRef" :model="profileForm" label-width="120px">
      <el-form-item label="邮箱" prop="email">
        <el-input v-model="profileForm.email" placeholder="请输入邮箱" type="email" />
      </el-form-item>
      <el-divider content-position="left">参赛信息</el-divider>
      <el-form-item label="参赛队伍名称" prop="team_name">
        <el-input v-model="profileForm.team_name" placeholder="请输入参赛队伍名称" />
      </el-form-item>
      <el-form-item label="学校/单位" prop="organization">
        <el-input v-model="profileForm.organization" placeholder="请输入学校/组织/单位名称" />
      </el-form-item>
      <el-form-item label="指导教师" prop="instructors">
        <el-input v-model="profileForm.instructors" type="textarea" :rows="2" placeholder="请输入指导老师列表，多个用逗号分隔" />
      </el-form-item>
    </el-form>
    <template #footer>
      <span class="dialog-footer">
        <el-button @click="editProfileDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveProfile" :loading="profileSaving">保存</el-button>
      </span>
    </template>
  </el-dialog>
  
  <!-- 新建提交对话框 -->
  <el-dialog
    v-model="dialogVisible"
    title="新建提交"
    width="600px"
  >
    <el-form ref="submissionFormRef" :model="newSubmission" :rules="formRules" label-width="100px">
      <el-form-item label="选择赛题" prop="challenge">
        <el-select v-model="newSubmission.challenge" placeholder="请选择要提交的赛题">
          <el-option
            v-for="challenge in availableChallenges"
            :key="challenge.id"
            :label="challenge.title"
            :value="challenge.id"
          >
            <span class="challenge-option">
              <span>{{ challenge.title }}</span>
              <el-tag size="small" :type="getDifficultyType(challenge.difficulty)" class="option-tag">
                {{ challenge.difficulty === 'easy' ? '简单' : challenge.difficulty === 'medium' ? '中等' : '困难' }}
              </el-tag>
            </span>
          </el-option>
        </el-select>
      </el-form-item>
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
    </el-form>
    <template #footer>
      <span class="dialog-footer">
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="info" @click="saveAsDraft" :loading="submitting">暂存</el-button>
        <el-button type="primary" @click="submitNewSubmission" :loading="submitting">提交</el-button>
      </span>
    </template>
  </el-dialog>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore, useChallengeStore, useSubmissionStore, api } from '../stores/index'
import { ElMessage, ElMessageBox } from 'element-plus'
import { 
  User, Document, Upload, DataAnalysis, SwitchButton, Setting
} from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()
const challengeStore = useChallengeStore()
const submissionStore = useSubmissionStore()
const activeMenu = ref('profile')

// 新建提交对话框相关
const dialogVisible = ref(false)
const newSubmission = ref({
  challenge: '',
  file: null
})
const fileList = ref([])
const uploadRef = ref(null)
const submissionFormRef = ref(null)
const submitting = ref(false)
const loadingSubmissions = ref(false)
const isEditMode = ref(false)

// 编辑个人信息对话框相关
const editProfileDialogVisible = ref(false)
const profileFormRef = ref(null)
const profileSaving = ref(false)
const profileForm = ref({
  email: '',
  team_name: '',
  organization: '',
  instructors: ''
})

// 表单验证规则
const formRules = {
  challenge: [
    { required: true, message: '请选择赛题', trigger: 'change' }
  ],
  file: [
    { required: true, message: '请选择要提交的文件', trigger: 'change' }
  ]
}

// 用户赛题数据，从数据库获取
const userChallenges = ref([])

// 获取当前发布的赛题
const fetchUserChallenges = async () => {
  try {
    await challengeStore.fetchChallenges()
    // 过滤出当前发布的赛题（截止日期在当前日期之后）
    const now = new Date()
    userChallenges.value = challengeStore.challenges.filter(challenge => new Date(challenge.deadline) > now)
    console.log('获取到的当前赛题:', userChallenges.value)
  } catch (error) {
    console.error('获取赛题失败:', error)
    ElMessage.error('获取赛题失败')
  }
}

// 初始化userSubmissions为空数组
const userSubmissions = ref([])

// 从API获取用户提交列表
const fetchUserSubmissions = async () => {
  loadingSubmissions.value = true
  try {
    const submissions = await submissionStore.fetchSubmissions()
    userSubmissions.value = submissions
    console.log('获取到的提交列表:', submissions)
  } catch (error) {
    console.error('获取提交列表失败:', error)
    ElMessage.error('获取提交列表失败')
  } finally {
    loadingSubmissions.value = false
  }
}

// 从store获取排名数据
const userRanking = ref({
  rank: 0,
  total_submissions: 0,
  average_score: 0,
  highest_score: 0,
  lowest_score: 0
})

const challengeRankings = ref([])
const finalRankings = ref([])
const paperRankings = ref({})
const currentPage = ref(1)
const pageSize = ref(50)
const totalRankings = ref(0)
// 试卷排名的分页状态
const paperPage = ref({
  A: 1,
  B: 1,
  C: 1
})
const paperPageSize = ref({
  A: 50,
  B: 50,
  C: 50
})
const paperTotal = ref({
  A: 0,
  B: 0,
  C: 0
})
// 赛题排名的分页状态
const challengePage = ref({})
const challengePageSize = ref({})
const challengeTotal = ref({})

// 获取排名数据
const fetchRankings = async (page = 1, pageSize = 50, paperType = null) => {
  try {
    console.log('开始获取排名数据...')
    const result = await submissionStore.fetchRankings(page, pageSize)
    console.log('获取排名数据结果:', result)
    console.log('Store中的赛题排名数据:', submissionStore.challengeRankings)
    console.log('Store中的综合排名数据:', submissionStore.finalRankings)
    // 更新本地状态
    if (submissionStore.currentUserRanking) {
      userRanking.value = submissionStore.currentUserRanking
      console.log('更新用户排名:', userRanking.value)
    }
    challengeRankings.value = submissionStore.challengeRankings
    finalRankings.value = submissionStore.finalRankings
    // 更新试卷排名数据
    if (result.data && result.data.paper_rankings) {
      paperRankings.value = result.data.paper_rankings
      // 更新试卷排名的分页信息
      for (const [type, data] of Object.entries(result.data.paper_rankings)) {
        paperTotal.value[type] = data.total || 0
        if (!paperType || paperType === type) {
          paperPage.value[type] = data.page || 1
          paperPageSize.value[type] = data.page_size || 50
        }
      }
      console.log('更新试卷排名数据:', paperRankings.value)
      console.log('更新试卷排名分页信息:', paperPage.value, paperPageSize.value, paperTotal.value)
    }
    // 更新总排名数
    if (result.data) {
      totalRankings.value = result.data.total || 0
    }
    // 更新赛题排名的分页信息
    for (const challenge of challengeRankings.value) {
      challengePage.value[challenge.challenge_id] = challenge.page || 1
      challengePageSize.value[challenge.challenge_id] = challenge.page_size || 50
      challengeTotal.value[challenge.challenge_id] = challenge.total || 0
    }
    console.log('更新赛题排名列表:', challengeRankings.value)
    console.log('更新赛题排名分页信息:', challengePage.value, challengePageSize.value, challengeTotal.value)
    console.log('更新综合排名列表:', finalRankings.value)
    console.log('更新总排名数:', totalRankings.value)
  } catch (error) {
    console.error('获取排名数据失败:', error)
    ElMessage.error('获取排名数据失败')
  }
}

// 处理页码大小变化
const handleSizeChange = (size) => {
  pageSize.value = size
  fetchRankings(currentPage.value, size)
}

// 处理页码变化
const handleCurrentChange = (current) => {
  currentPage.value = current
  fetchRankings(current, pageSize.value)
}

// 处理试卷排名页码大小变化
const handlePaperSizeChange = (size, paperType) => {
  paperPageSize.value[paperType] = size
  fetchRankings(size, size, paperType)
}

// 处理试卷排名页码变化
const handlePaperCurrentChange = (current, paperType) => {
  paperPage.value[paperType] = current
  fetchRankings(current, paperPageSize.value[paperType], paperType)
}

// 处理赛题排名页码大小变化
const handleChallengeSizeChange = (size, challengeId) => {
  challengePageSize.value[challengeId] = size
  // 这里需要重新获取该赛题的排名数据，目前API不支持按赛题分页，后续可以扩展
  ElMessage.info('赛题排名分页功能正在开发中')
}

// 处理赛题排名页码变化
const handleChallengeCurrentChange = (current, challengeId) => {
  challengePage.value[challengeId] = current
  // 这里需要重新获取该赛题的排名数据，目前API不支持按赛题分页，后续可以扩展
  ElMessage.info('赛题排名分页功能正在开发中')
}

// 可用赛题列表，用于新建提交时选择
const availableChallenges = ref([])

// 获取可用赛题（从数据库读取）
const fetchAvailableChallenges = async () => {
  try {
    await challengeStore.fetchChallenges()
    // 过滤出当前发布的赛题（截止日期在当前日期之后）
    const now = new Date()
    availableChallenges.value = challengeStore.challenges.filter(challenge => new Date(challenge.deadline) > now)
    console.log('获取到的可用赛题:', availableChallenges.value)
  } catch (error) {
    console.error('获取可用赛题失败:', error)
    ElMessage.error('获取可用赛题失败')
  }
}

const handleMenuSelect = (key) => {
  activeMenu.value = key
  if (key === 'admin') {
    router.push('/admin')
  }
}

const handleLogout = () => {
  userStore.logout()
  ElMessage.success('退出登录成功')
  router.push('/')
}

const getDifficultyType = (difficulty) => {
  switch (difficulty) {
    case 'A': return 'success'
    case 'B': return 'warning'
    case 'C': return 'danger'
    default: return ''
  }
}

const getChallengeType = (type) => {
  switch (type) {
    case 'perception': return '感知'
    case 'planning': return '规控'
    case 'comprehensive': return '综合'
    default: return type
  }
}

const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleString()
}

const formatScore = (value) => value === null || value === undefined ? '-' : Number(value).toFixed(3)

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

// 删除提交
const deleteSubmission = async (submission) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除该提交吗？删除后不可恢复！`,
      '删除确认',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    await api.delete(`submissions/${submission.id}/`)
    ElMessage.success('删除成功')
    await fetchUserSubmissions()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败：' + (error.message || '未知错误'))
    }
  }
}

// 编辑提交
const editSubmission = (submission) => {
  isEditMode.value = true
  newSubmission.value = {
    id: submission.id,
    challenge: submission.challenge_id,
    file: null,
    originalFileName: submission.file_url ? submission.file_url.split('/').pop() : null
  }
  if (submission.file_url) {
    const fileName = submission.file_url.split('/').pop()
    fileList.value = [{
      name: fileName,
      url: submission.file_url,
      status: 'success',
      uid: Date.now()
    }]
  }
  dialogVisible.value = true
}

// 提交暂存的提交
const submitStagedSubmission = async (submission) => {
  try {
    await ElMessageBox.confirm(
      '确定要提交该暂存吗？提交后将无法再编辑！',
      '提交确认',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'info'
      }
    )
    // 更新提交状态为 reviewing
    await api.patch(`submissions/${submission.id}/`, { status: 'reviewing' })
    ElMessage.success('提交成功，请等待审核')
    await fetchUserSubmissions()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('提交失败：' + (error.message || '未知错误'))
    }
  }
}

// 显示编辑个人信息对话框
const showEditProfileDialog = () => {
  profileForm.value = {
    email: userStore.user?.email || '',
    team_name: userStore.user?.team_name || '',
    organization: userStore.user?.organization || '',
    instructors: userStore.user?.instructors || ''
  }
  editProfileDialogVisible.value = true
}

// 保存个人信息
const saveProfile = async () => {
  profileSaving.value = true
  try {
    const updateData = {
      email: profileForm.value.email,
      team_name: profileForm.value.team_name,
      organization: profileForm.value.organization,
      instructors: profileForm.value.instructors
    }
    const response = await api.patch(`users/${userStore.user.id}/`, updateData)
    
    // 更新本地存储的用户信息
    userStore.user = { ...userStore.user, ...response.data }
    localStorage.setItem('user', JSON.stringify(userStore.user))
    
    ElMessage.success('个人信息更新成功')
    editProfileDialogVisible.value = false
  } catch (error) {
    ElMessage.error('个人信息更新失败')
    console.error('更新个人信息失败:', error)
  } finally {
    profileSaving.value = false
  }
}

// 获取当前用户的排名
const getUserRank = () => {
  if (!userStore.user) return 0
  const userRank = finalRankings.value.find(item => item.team_id === userStore.user.id)
  return userRank ? userRank.rank : 0
}

// 显示新建提交对话框
const showNewSubmissionDialog = () => {
  // 重置表单
  newSubmission.value = {
    challenge: '',
    file: null
  }
  fileList.value = []
  isEditMode.value = false
  dialogVisible.value = true
}

// 再次提交缓存的提交
const resubmitSubmission = (submission) => {
  // 打开新建提交对话框
  dialogVisible.value = true
  // 预填充赛题选择和原提交信息
  newSubmission.value = {
    challenge: submission.challenge_id || submission.challenge,
    file: null,
    originalSubmissionId: submission.id,
    originalFileName: submission.file ? submission.file.split('/').pop() : null
  }
  // 如果原提交有文件，显示文件名
  if (submission.file) {
    const fileName = submission.file.split('/').pop()
    fileList.value = [{
      name: fileName,
      url: submission.file,
      status: 'success',
      uid: Date.now()
    }]
  } else {
    fileList.value = []
  }
  // 提示用户可以选择新的文件或使用原文件
  ElMessage.info('请选择新的文件替换，或直接提交使用原文件')
}

// 处理文件选择
const handleFileChange = (file, currentFiles) => {
  newSubmission.value.file = file.raw
  // 更新文件列表，确保只有一个文件
  fileList.value = [file]
}

// 提交新的提交
const submitNewSubmission = async () => {
  // 表单验证
  if (!newSubmission.value.challenge) {
    ElMessage.error('请选择赛题')
    return
  }
  
  // 检查是否有原提交ID但没有选择新文件
  if (newSubmission.value.originalSubmissionId && !newSubmission.value.file) {
    // 使用原提交的文件，直接提交
    await resubmitWithOriginalFile('pending')
    return
  }
  
  // 如果是编辑模式且没有选择新文件，只更新状态
  if (isEditMode.value && !newSubmission.value.file) {
    await submitStagedSubmission({ id: newSubmission.value.id })
    return
  }
  
  // 检查是否选择了新文件
  if (!newSubmission.value.file) {
    ElMessage.error('请选择要提交的文件')
    return
  }
  
  // 检查文件格式
  const allowedExtensions = ['.zip', '.py', '.cpp', '.c', '.java']
  const fileName = newSubmission.value.file.name
  const fileExtension = fileName.substring(fileName.lastIndexOf('.'))
  if (!allowedExtensions.includes(fileExtension)) {
    ElMessage.error('文件格式不支持，请上传 .zip, .py, .cpp, .c, .java 格式的文件')
    return
  }
  
  // 检查文件大小（限制为10MB）
  if (newSubmission.value.file.size > 10 * 1024 * 1024) {
    ElMessage.error('文件大小超过限制，请上传小于10MB的文件')
    return
  }
  
  // 调试日志：检查challenge的值和类型
  console.log('提交前调试信息:')
  console.log('isEditMode:', isEditMode.value)
  console.log('challenge值:', newSubmission.value.challenge)
  console.log('challenge类型:', typeof newSubmission.value.challenge)
  console.log('file值:', newSubmission.value.file)
  console.log('file类型:', typeof newSubmission.value.file)
  
  submitting.value = true
  try {
    if (isEditMode.value) {
      // 编辑模式：更新现有提交
      const formData = new FormData()
      formData.append('challenge', newSubmission.value.challenge)
      formData.append('file', newSubmission.value.file)
      formData.append('status', 'staged')
      
      await api.put(`submissions/${newSubmission.value.id}/`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      ElMessage.success('保存成功')
    } else {
      // 创建模式：创建新提交
      const result = await submissionStore.submitAlgorithm({
        challenge: newSubmission.value.challenge,
        file: newSubmission.value.file,
        status: 'reviewing'
      })
      console.log('提交成功结果:', result)
      ElMessage.success('提交成功，请等待审核')
    }
    dialogVisible.value = false
    
    // 刷新提交列表
    await fetchUserSubmissions()
  } catch (error) {
    console.error('提交失败:', error)
    console.error('错误响应:', error.response)
    
    // 构建详细的错误消息
    let errorMessage = isEditMode.value ? '保存失败：' : '提交失败：'
    if (error.response?.data?.detail) {
      errorMessage += error.response.data.detail
    } else if (error.response?.data) {
      if (typeof error.response.data === 'object') {
        for (const [field, msgs] of Object.entries(error.response.data)) {
          errorMessage += `${field}: ${msgs.join(', ')} `
        }
      } else {
        errorMessage += error.response.data
      }
    } else if (error.message) {
      errorMessage += error.message
    } else {
      errorMessage += '未知错误'
    }
    
    ElMessage.error(errorMessage)
  } finally {
    submitting.value = false
  }
}

// 暂存新的提交
const saveAsDraft = async () => {
  // 表单验证
  if (!newSubmission.value.challenge) {
    ElMessage.error('请选择赛题')
    return
  }
  
  // 检查是否有原提交ID但没有选择新文件
  if (newSubmission.value.originalSubmissionId && !newSubmission.value.file) {
    // 使用原提交的文件，直接暂存
    await resubmitWithOriginalFile('staged')
    return
  }
  
  // 如果是编辑模式，即使没有选择新文件也允许保存（只更新其他信息）
  if (!isEditMode.value && !newSubmission.value.file) {
    ElMessage.error('请选择要提交的文件')
    return
  }
  
  if (newSubmission.value.file) {
    // 检查文件格式
    const allowedExtensions = ['.zip', '.py', '.cpp', '.c', '.java']
    const fileName = newSubmission.value.file.name
    const fileExtension = fileName.substring(fileName.lastIndexOf('.'))
    if (!allowedExtensions.includes(fileExtension)) {
      ElMessage.error('文件格式不支持，请上传 .zip, .py, .cpp, .c, .java 格式的文件')
      return
    }
    
    // 检查文件大小（限制为10MB）
    if (newSubmission.value.file.size > 10 * 1024 * 1024) {
      ElMessage.error('文件大小超过限制，请上传小于10MB的文件')
      return
    }
  }
  
  submitting.value = true
  try {
    if (isEditMode.value) {
      // 编辑模式：更新现有提交
      const formData = new FormData()
      formData.append('challenge', newSubmission.value.challenge)
      formData.append('status', 'staged')
      if (newSubmission.value.file) {
        formData.append('file', newSubmission.value.file)
      }
      
      await api.put(`submissions/${newSubmission.value.id}/`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      ElMessage.success('保存成功')
    } else {
      // 创建模式：创建新的暂存提交
      const result = await submissionStore.submitAlgorithm({
        challenge: newSubmission.value.challenge,
        file: newSubmission.value.file,
        status: 'staged'
      })
      console.log('暂存成功结果:', result)
      ElMessage.success('暂存成功')
    }
    dialogVisible.value = false
    
    // 刷新提交列表
    await fetchUserSubmissions()
  } catch (error) {
    console.error('暂存失败:', error)
    
    // 构建详细的错误消息
    let errorMessage = isEditMode.value ? '保存失败：' : '暂存失败：'
    if (error.response?.data?.detail) {
      errorMessage += error.response.data.detail
    } else if (error.response?.data) {
      if (typeof error.response.data === 'object') {
        for (const [field, msgs] of Object.entries(error.response.data)) {
          errorMessage += `${field}: ${msgs.join(', ')} `
        }
      } else {
        errorMessage += error.response.data
      }
    } else if (error.message) {
      errorMessage += error.message
    } else {
      errorMessage += '未知错误'
    }
    
    ElMessage.error(errorMessage)
  } finally {
    submitting.value = false
  }
}

// 使用原提交的文件再次提交
const resubmitWithOriginalFile = async (status) => {
  submitting.value = true
  try {
    // 确保challenge是数字类型
    let challengeId
    if (typeof newSubmission.value.challenge === 'object' && newSubmission.value.challenge !== null) {
      // 如果challenge是一个对象，尝试获取其id属性
      challengeId = parseInt(newSubmission.value.challenge.id || newSubmission.value.challenge, 10)
    } else {
      // 否则直接转换
      challengeId = parseInt(newSubmission.value.challenge, 10)
    }
    
    console.log('Resubmit challengeId:', challengeId)
    console.log('Resubmit challengeId type:', typeof challengeId)
    
    // 调用后端API，使用原提交的文件创建新提交
    const response = await api.post('submissions/resubmit/', {
      original_submission_id: newSubmission.value.originalSubmissionId,
      challenge: challengeId,
      status: status
    })
    console.log('使用原文件提交成功结果:', response.data)
    ElMessage.success(status === 'pending' ? '提交成功，请等待评测' : '暂存成功')
    dialogVisible.value = false
    
    // 刷新提交列表
    await fetchUserSubmissions()
  } catch (error) {
    console.error('使用原文件提交失败:', error)
    console.error('错误响应:', error.response)
    console.error('错误状态:', error.response?.status)
    console.error('错误数据:', error.response?.data)
    console.error('错误消息:', error.message)
    
    // 构建详细的错误消息
    let errorMessage = status === 'pending' ? '提交失败：' : '暂存失败：'
    if (error.response?.data?.detail) {
      errorMessage += error.response.data.detail
    } else if (error.response?.data) {
      // 处理字段错误
      if (typeof error.response.data === 'object') {
        for (const [field, msgs] of Object.entries(error.response.data)) {
          errorMessage += `${field}: ${msgs.join(', ')} `
        }
      } else {
        errorMessage += error.response.data
      }
    } else if (error.message) {
      errorMessage += error.message
    } else {
      errorMessage += '未知错误'
    }
    
    ElMessage.error(errorMessage)
  } finally {
    submitting.value = false
  }
}

onMounted(() => {
  // 检查URL参数，设置初始菜单
  if (route.query.active) {
    activeMenu.value = route.query.active
  }
  
  // 加载排名数据（不需要登录）
  // 评测与排名在当前版本暂未开放。
  
  // 如果用户已登录，加载其他数据
  if (userStore.user) {
    // 加载用户提交列表
    // 提交记录在当前版本暂未开放。
    // 加载用户赛题
    fetchUserChallenges()
    // 加载可用赛题
    fetchAvailableChallenges()
  }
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

.user-profile-container {
  padding: 20px;
  background: #ffffff;
  min-height: 100vh;
  color: #000000;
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

.profile-section {
  margin-bottom: 30px;
}

.card-header {
  font-size: 20px;
  font-weight: 600;
  color: #165dff;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.profile-section .el-card {
  background: #ffffff !important;
  border: 1px solid rgba(22, 93, 255, 0.2) !important;
  border-radius: 12px !important;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1) !important;
  color: #000000 !important;
  margin-bottom: 20px;
}

.profile-section .el-card:hover {
  transform: translateY(-5px) !important;
  box-shadow: 0 12px 40px rgba(22, 93, 255, 0.2) !important;
  border-color: rgba(22, 93, 255, 0.4) !important;
}

/* 个人信息样式 */
:deep(.el-descriptions) {
  background: #f8fafc;
  border: 1px solid rgba(22, 93, 255, 0.2);
  border-radius: 8px;
  color: #000000 !important;
}

:deep(.el-descriptions__label) {
  color: #000000 !important;
  font-weight: 500;
}

:deep(.el-descriptions__content) {
  color: #000000 !important;
}

:deep(.el-descriptions__border-inner) {
  border-color: rgba(22, 93, 255, 0.2) !important;
}

/* 赛题卡片样式 */
.challenge-card {
  background: #ffffff !important;
  border: 1px solid rgba(22, 93, 255, 0.2) !important;
  border-radius: 12px !important;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1) !important;
  transition: all 0.3s ease !important;
  margin-bottom: 20px;
}

.challenge-card:hover {
  transform: translateY(-5px) !important;
  box-shadow: 0 12px 40px rgba(22, 93, 255, 0.2) !important;
  border-color: rgba(22, 93, 255, 0.4) !important;
}

.challenge-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px 20px;
  border-bottom: 1px solid rgba(22, 93, 255, 0.2);
}

.challenge-card-header span {
  color: #165dff;
  font-weight: 600;
  font-size: 18px;
}

.challenge-card-content {
  padding: 20px;
  color: #000000;
}

.challenge-card-content p {
  line-height: 1.6;
  margin-bottom: 20px;
  color: #000000;
}

.challenge-meta {
  margin: 20px 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
  padding: 15px;
  background: rgba(22, 93, 255, 0.1);
  border-radius: 8px;
  border: 1px solid rgba(22, 93, 255, 0.2);
}

.challenge-meta .el-text {
  color: #000000 !important;
  font-size: 14px;
}

.challenge-actions {
  margin-top: 20px;
  display: flex;
  gap: 15px;
}

.challenge-actions .el-button {
  border-radius: 6px;
  font-weight: 500;
  transition: all 0.3s ease;
}

.challenge-actions .el-button:nth-child(1) {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%);
  border: none;
  color: #ffffff;
}

.challenge-actions .el-button:nth-child(1):hover {
  background: linear-gradient(135deg, #0f3460 0%, #165dff 100%);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.4);
  color: #ffffff;
}

/* 排名卡片样式 */
.rank-card {
  text-align: center;
  padding: 30px;
  margin-bottom: 30px;
}

.rank-info {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 50px;
}

.rank-number {
  font-size: 72px;
  font-weight: 700;
  color: #ffffff;
  background: #165dff;
  border-radius: 50%;
  width: 150px;
  height: 150px;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 2px solid rgba(22, 93, 255, 0.4);
}

.rank-stats {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.stat-item {
  text-align: left;
}

.stat-label {
  display: block;
  color: #666666;
  font-size: 14px;
  margin-bottom: 5px;
}

.stat-value {
  display: block;
  color: #165dff;
  font-size: 24px;
  font-weight: 600;
}

.section-title {
  color: #165dff;
  font-size: 20px;
  font-weight: 600;
  margin: 0 0 20px 0;
}

/* 表格样式 */
:deep(.el-table) {
  background: #ffffff !important;
  border: 1px solid rgba(22, 93, 255, 0.2) !important;
  border-radius: 12px !important;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1) !important;
}

:deep(.el-table__header-wrapper) {
  border-bottom: 1px solid rgba(22, 93, 255, 0.2) !important;
}

:deep(.el-table__header-wrapper th) {
  background: #165dff !important;
  color: #ffffff !important;
  font-weight: 600 !important;
  border-bottom: 1px solid rgba(22, 93, 255, 0.2) !important;
}

:deep(.el-table__body-wrapper tr) {
  color: #000000 !important;
  border-bottom: 1px solid rgba(22, 93, 255, 0.2) !important;
}

:deep(.el-table__body-wrapper tr:hover) {
  background: rgba(22, 93, 255, 0.1) !important;
}

:deep(.el-table__body-wrapper td) {
  color: #000000 !important;
  border-bottom: 1px solid rgba(22, 93, 255, 0.2) !important;
}

:deep(.el-empty) {
  color: #666666 !important;
}

/* 分页样式 */
.pagination-container {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
  align-items: center;
}

:deep(.el-pagination) {
  background: #ffffff !important;
  padding: 10px;
  border-radius: 8px;
  border: 1px solid rgba(22, 93, 255, 0.2) !important;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1) !important;
}

:deep(.el-pagination__item) {
  border: 1px solid rgba(22, 93, 255, 0.2) !important;
  color: #333333 !important;
}

:deep(.el-pagination__item:hover) {
  border-color: #165dff !important;
  color: #165dff !important;
}

:deep(.el-pagination__item.is-active) {
  background-color: #165dff !important;
  border-color: #165dff !important;
  color: #ffffff !important;
}

:deep(.el-pagination__button:hover) {
  color: #165dff !important;
}

/* 对话框样式 */
.challenge-option {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
}

.option-tag {
  margin-left: 10px;
}
</style>
