import { defineStore } from 'pinia'
import { api } from './index'

export const useCommentsStore = defineStore('comments', {
  state: () => ({
    comments: [],
    currentComment: null
  }),
  actions: {
    async fetchComments(params = {}) {
      const response = await api.get('comments/', { params })
      console.log('API响应:', response)
      console.log('API响应数据:', response.data)
      console.log('API响应数据类型:', typeof response.data)
      console.log('API响应数据是否是数组:', Array.isArray(response.data))
      // 检查response.data是否是数组
      if (Array.isArray(response.data)) {
        // 如果是数组，直接使用
        this.comments = response.data
        return response.data
      } else if (response.data.results) {
        // 如果有results字段，使用results
        this.comments = response.data.results
        return response.data
      } else {
        // 其他情况，使用空数组
        this.comments = []
        return { results: [], count: 0 }
      }
    },
    async fetchCommentDetail(id) {
      const response = await api.get(`comments/${id}/`)
      this.currentComment = response.data
      return response.data
    },
    async createComment(data) {
      const response = await api.post('comments/', data)
      this.comments.unshift(response.data)
      return response.data
    },
    async updateCommentStatus(id, status) {
      let response
      if (status === 'approved') {
        response = await api.post(`comments/${id}/approve/`)
      } else if (status === 'rejected') {
        response = await api.post(`comments/${id}/reject/`)
      } else {
        response = await api.patch(`comments/${id}/`, { status })
      }
      const index = this.comments.findIndex(comment => comment.id === id)
      if (index !== -1) {
        this.comments[index] = response.data
      }
      return response.data
    },
    async deleteComment(id) {
      await api.delete(`comments/${id}/`)
      this.comments = this.comments.filter(comment => comment.id !== id)
    },
    async clearAllComments() {
      await api.delete('comments/clear/')
      this.comments = []
    }
  }
})