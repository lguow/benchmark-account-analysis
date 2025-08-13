import { defineStore } from 'pinia'
import axios from 'axios'
import { ElMessage } from 'element-plus'

export const useAccountStore = defineStore('account', {
  state: () => ({
    accounts: [],
    loading: false,
    currentAccount: null,
    contents: [],
  }),

  actions: {
    async fetchAccounts(params = {}) {
      this.loading = true
      try {
        const { data, status } = await axios.get('/api/accounts', { params })
        if (data.success && status === 200) {
          this.accounts = data.data
        }
      } catch (error) {
        console.error('获取账号列表失败:', error)
        ElMessage.error('获取账号列表失败')
      } finally {
        this.loading = false
      }
    },

    async addAccount(accountData) {
      try {
        const { data, status } = await axios.post('/api/accounts', accountData)
        if (data.success && status === 200) {
          ElMessage.success('添加账号成功')
          await this.fetchAccounts()
          return true
        }
      } catch (error) {
        console.error('添加账号失败:', error)
        ElMessage.error('添加账号失败')
        return false
      }
    },

    async updateAccount(id, data) {
      try {
        const { data: res, status } = await axios.put(`/api/accounts/${id}`, data)
        if (res.success && status === 200) {
          ElMessage.success('更新账号成功')
          await this.fetchAccounts()
          return true
        }
      } catch (error) {
        console.error('更新账号失败:', error)
        ElMessage.error('更新账号失败')
        return false
      }
    },

    async deleteAccount(id) {
      try {
        const { data, status } = await axios.delete(`/api/accounts/${id}`)
        if (data.success && status === 200) {
          ElMessage.success('删除账号成功')
          await this.fetchAccounts()
          return true
        }
      } catch (error) {
        console.error('删除账号失败:', error)
        ElMessage.error('删除账号失败')
        return false
      }
    },

    async fetchAccountDetail(id) {
      try {
        const { data, status } = await axios.get(`/api/accounts/${id}`)
        if (data.success && status === 200) {
          this.currentAccount = data.data
          return data.data
        }
      } catch (error) {
        console.error('获取账号详情失败:', error)
        ElMessage.error('获取账号详情失败')
        return null
      }
    },

    async fetchAccountContents(id) {
      try {
        const { data, status } = await axios.get(`/api/accounts/${id}/contents`)
        if (data.success && status === 200) {
          this.contents = data.data
          return data.data
        }
      } catch (error) {
        console.error('获取内容列表失败:', error)
        ElMessage.error('获取内容列表失败')
        return []
      }
    },

    async collectAccountData(id) {
      try {
        const { data, status } = await axios.post(`/api/collectAccount/${id}`)
        if (data.success && status === 200) {
          ElMessage.success('数据采集成功')
          // await this.fetchAccountDetail(id)
          // await this.fetchAccountContents(id)
          return true
        }
      } catch (error) {
        console.error('数据采集失败:', error)
        if (error.response.status === 401) {
          ElMessage.error('数据采集失败，需要先登录')
          return false
        }
        if (error.response.status === 500) {
          ElMessage.error('数据采集失败，服务器错误')
          return false
        }
        ElMessage.error('数据采集失败')
        return false
      }
    },
    async collectContentData(id) {
      try {
        const { data, status } = await axios.post(`/api/collectContent/${id}`)
        if (data.success && status === 200) {
          ElMessage.success('数据采集成功')
          return true
        }
      } catch (error) {
        console.error('数据采集失败:', error)
        ElMessage.error('数据采集失败')
        return false
      }
    },

    async analyzeContent(id) {
      try {
        const { data, status } = await axios.post(`/api/analyze/${id}`)
        if (data.success && status === 200) {
          ElMessage.success('AI分析成功')
          return true
        }
      } catch (error) {
        console.error('AI分析失败:', error)
        ElMessage.error('AI分析失败')
        return false
      }
    },

    async deleteContent(id) {
      try {
        const { data, status } = await axios.delete(`/api/contents/${id}`)
        if (data.success && status === 200) {
          ElMessage.success('删除成功')
          await this.fetchAccountContents(this.currentAccount.id)
          await this.fetchAccountDetail(this.currentAccount.id)
          return true
        }
      } catch (error) {
        console.error('删除失败:', error)
        ElMessage.error('删除失败')
        return false
      }
    },

    async batchDeleteContent(ids) {
      try {
        const { data, status } = await axios.delete(`/api/contents/batch`, { data: { ids } })
        if (data.success && status === 200) {
          return true
        }
      } catch (error) {
        console.error('删除失败:', error)
        return false
      }
    },
  },
})
