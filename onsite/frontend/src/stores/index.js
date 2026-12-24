import { installAvailability } from '../availability'
import { defineStore } from 'pinia'
import axios from 'axios'

// 创建axios实例
export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || '/onsite/api/',
  timeout: 10000
})
installAvailability(api)


// 请求拦截器，添加token
api.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  console.log('请求拦截器 token:', token)
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  console.log('请求拦截器 config:', config)
  return config
})

// 响应拦截器，处理token过期
api.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401 && error.config?.url !== 'users/login/') {
      // token过期，清除本地存储并跳转到首页
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      window.location.href = '/onsite/'
    }
    return Promise.reject(error)
  }
)

export const useUserStore = defineStore('user', {
  state: () => ({
    user: JSON.parse(localStorage.getItem('user')) || null,
    token: localStorage.getItem('token') || null
  }),
  actions: {
    async login(credentials) {
      const response = await api.post('users/login/', credentials)
      this.token = response.data.access
      this.user = response.data.user
      localStorage.setItem('token', this.token)
      localStorage.setItem('user', JSON.stringify(this.user))
      return response.data
    },
    async register(userData) {
      const response = await api.post('users/register/', userData)
      return response.data
    },
    logout() {
      this.token = null
      this.user = null
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    }
  }
})

export const useChallengeStore = defineStore('challenge', {
  state: () => ({
    challenges: [],
    currentChallenge: null
  }),
  actions: {
    async fetchChallenges() {
      const response = await api.get('challenges/')
      // 只有当数据不同时才更新，避免不必要的UI更新
      if (JSON.stringify(this.challenges) !== JSON.stringify(response.data)) {
        this.challenges = response.data
      }
      return response.data
    },
    async fetchChallengeDetail(id) {
      const response = await api.get(`challenges/${id}/`)
      this.currentChallenge = response.data
      return response.data
    },
    async downloadChallengeFile(url) {
      window.open(url, '_blank')
    }
  }
})

export const useSubmissionStore = defineStore('submission', {
  state: () => ({
    submissions: [],
    currentSubmission: null,
    challengeRankings: [],
    finalRankings: [],
    paperRankings: {},
    currentUserRanking: null
  }),
  actions: {
    async fetchSubmissions() {
      const response = await api.get('submissions/')
      // 后端返回格式为 {items: [...], total: ...}
      const items = response.data.items || response.data
      this.submissions = items
      return items
    },
    async fetchSubmissionDetail(id) {
      const response = await api.get(`submissions/${id}/`)
      this.currentSubmission = response.data
      return response.data
    },
    async submitAlgorithm(data) {
      console.log('Store submitAlgorithm data:', data)
      
      let formData
      let challengeId
      let file
      
      // 判断data是否为FormData对象
      if (data instanceof FormData) {
        // 已经是FormData，直接使用
        formData = data
        // 使用get方法获取FormData中的值
        const challengeStr = data.get('challenge')
        challengeId = parseInt(challengeStr, 10)
        file = data.get('file')
      } else {
        // 不是FormData，创建新的FormData
        formData = new FormData()
        if (typeof data.challenge === 'object' && data.challenge !== null) {
          challengeId = parseInt(data.challenge.id || data.challenge, 10)
        } else {
          challengeId = parseInt(data.challenge, 10)
        }
        file = data.file
        
        formData.append('challenge', challengeId)
        formData.append('file', file)
        if (data.status) {
          formData.append('status', data.status)
        }
      }
      
      console.log('Parsed challengeId:', challengeId)
      console.log('File:', file)
      
      const response = await api.post('submissions/', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      return response.data
    },
    async updateSubmission(data) {
      console.log('Store updateSubmission data:', data)
      console.log('Store challenge type:', typeof data.challenge)
      console.log('Store challenge value:', data.challenge)
      console.log('Store status:', data.status)
      
      const formData = new FormData()
      // 确保challenge是数字类型
      const challengeId = parseInt(data.challenge, 10)
      console.log('Parsed challengeId:', challengeId)
      console.log('Parsed challengeId type:', typeof challengeId)
      
      formData.append('challenge', challengeId)
      formData.append('file', data.file)
      // 如果提供了status参数，则添加到formData中
      if (data.status) {
        formData.append('status', data.status)
      }
      
      const response = await api.put(`submissions/${data.id}/`, formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      })
      return response.data
    },
    async fetchRankings(page = 1, pageSize = 50) {
      try {
        console.log('开始调用rankings API...')
        const response = await api.get('v1/competitions/1/leaderboard/', {
          params: {
            page: page,
            page_size: pageSize
          }
        })
        console.log('rankings API返回数据:', response.data)
        // 新的API响应格式
        if (response.data.code === 0 && response.data.data) {
          this.finalRankings = response.data.data.items || []
          this.challengeRankings = response.data.data.challenge_rankings || [] // 赛题排名
          this.paperRankings = response.data.data.paper_rankings || {} // 试卷排名
          this.currentUserRanking = {} // 暂时为空，因为新API不返回当前用户排名
          console.log('更新store中的finalRankings:', this.finalRankings)
          console.log('更新store中的challengeRankings:', this.challengeRankings)
          console.log('更新store中的paperRankings:', this.paperRankings)
        } else {
          this.challengeRankings = []
          this.finalRankings = []
          this.paperRankings = {}
          this.currentUserRanking = {}
        }
        return response.data
      } catch (error) {
        console.error('调用rankings API失败:', error)
        this.challengeRankings = []
        this.finalRankings = []
        this.paperRankings = {}
        this.currentUserRanking = {}
        throw error
      }
    },
    async evaluateSubmission(id) {
      // 评测任务可能需要较长时间，设置更长的超时时间（5分钟）
      const response = await api.post(`submissions/${id}/evaluate/`, {}, {
        timeout: 300000  // 5分钟超时
      })
      return response.data
    }

  }
})