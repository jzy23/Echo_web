<template>
  <div class="login-container">
    <el-card class="login-card">
      <template #header>
        <div class="card-header">
          <span>用户登录</span>
        </div>
      </template>
      <el-form ref="loginFormRef" :model="loginForm" :rules="loginRules" label-width="80px">
        <el-form-item label="用户名" prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item label="密码" prop="password">
          <el-input v-model="loginForm.password" placeholder="请输入密码" type="password" show-password />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="submitLogin" :loading="loading" style="width: 100%">登录</el-button>
        </el-form-item>
        <el-form-item>
          <el-button type="text" @click="$router.push('/register')">没有账号？去注册</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useUserStore } from '../stores/index'
import { ElMessage } from 'element-plus'

const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)
const loginFormRef = ref(null)
const loginForm = reactive({
  username: '',
  password: ''
})

const loginRules = {
  username: [
    { required: true, message: '请输入用户名', trigger: 'blur' }
  ],
  password: [
    { required: true, message: '请输入密码', trigger: 'blur' }
  ]
}

const submitLogin = async () => {
  if (loginFormRef.value) {
    loginFormRef.value.validate((valid) => {
      if (valid) {
        console.log('开始登录，表单数据:', loginForm)
        loading.value = true
        userStore.login(loginForm)
          .then((response) => {
            console.log('登录成功，返回数据:', response)
            console.log('用户信息:', userStore.user)
            console.log('Token:', userStore.token)
            ElMessage.success('登录成功')
            console.log('准备跳转到/profile')
            router.push('/profile')
          })
          .catch(error => {
            console.log('登录失败，错误信息:', error)
            console.log('错误响应:', error.response)
            ElMessage.error('登录失败：' + (error.response?.data?.detail || '用户名或密码错误'))
          })
          .finally(() => {
            loading.value = false
          })
      }
    })
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: #ffffff;
  padding: 20px;
  min-width: 1200px;
}

.login-card {
  width: 500px;
  background: #ffffff !important;
  border: 1px solid #e4e7ed !important;
  border-radius: 12px !important;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1) !important;
  color: #000000 !important;
}

.card-header {
  display: flex;
  justify-content: center;
  align-items: center;
  font-size: 24px;
  font-weight: 700;
  color: #000000 !important;
  padding: 20px 0;
  border-bottom: 1px solid #e4e7ed !important;
}

/* 表单样式 */
.el-form {
  padding: 30px;
}

.el-form-item__label {
  color: #000000 !important;
  font-weight: 500;
}

.el-form-item__content {
  color: #000000 !important;
}

/* 输入框样式 */
:deep(.el-input) {
  width: 100%;
}

:deep(.el-input__wrapper) {
  background: #ffffff !important;
  border: 1px solid #dcdfe6 !important;
  border-radius: 6px !important;
}

:deep(.el-input__input) {
  color: #000000 !important;
}

:deep(.el-input__wrapper:hover),
:deep(.el-input__wrapper.is-focus) {
  border-color: #165dff !important;
  box-shadow: 0 0 0 2px rgba(22, 93, 255, 0.2) !important;
}

/* 按钮样式 */
.el-button {
  border-radius: 6px !important;
  font-weight: 500 !important;
  transition: all 0.3s ease !important;
  margin-right: 10px !important;
}

.el-button--primary {
  background: linear-gradient(135deg, #165dff 0%, #0f3460 100%) !important;
  border: none !important;
  width: 100% !important;
  margin-right: 0 !important;
  margin-bottom: 15px !important;
  color: #ffffff !important;
}

.el-button--primary:hover {
  background: linear-gradient(135deg, #0f3460 0%, #165dff 100%) !important;
  transform: translateY(-2px) !important;
  box-shadow: 0 4px 12px rgba(22, 93, 255, 0.4) !important;
  color: #ffffff !important;
}

.el-button--text {
  color: #165dff !important;
  width: 100% !important;
  margin-right: 0 !important;
}

.el-button--text:hover {
  color: #0f3460 !important;
  background: rgba(22, 93, 255, 0.1) !important;
}
</style>