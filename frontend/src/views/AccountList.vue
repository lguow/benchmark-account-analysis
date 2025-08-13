<template>
  <div class="account-list">
    <!-- 查询条件 -->
    <el-card class="search-card">
      <el-form :model="searchForm" inline :label-width="90">
        <el-form-item label="平台类型">
          <el-select
            v-model="searchForm.platform"
            placeholder="请选择平台"
            style="width: 220px"
            clearable
          >
            <el-option label="抖音" value="抖音" key="抖音" />
            <el-option label="快手" value="快手" key="快手" />
            <el-option label="小红书" value="小红书" key="小红书" />
          </el-select>
        </el-form-item>
        <el-form-item label="昵  称">
          <el-input
            v-model="searchForm.nickname"
            placeholder="请输入昵称"
            style="width: 220px"
            clearable
          />
        </el-form-item>
        <el-form-item label="粉丝数大于">
          <el-input-number
            v-model="searchForm.min_followers"
            :min="0"
            placeholder="粉丝数"
            style="width: 220px"
          />
        </el-form-item>
        <el-form-item label="更新频率">
          <el-select
            v-model="searchForm.update_frequency"
            placeholder="请选择更新频率"
            style="width: 220px"
            clearable
          >
            <el-option label="每日" value="每日" />
            <el-option label="每周" value="每周" />
            <el-option label="每月" value="每月" />
          </el-select>
        </el-form-item>
        <el-form-item label="采集日期">
          <el-date-picker v-model="searchForm.collect_date" type="date" placeholder="选择日期" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">查询</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card>
      <!-- 操作按钮 -->
      <div class="action-buttons">
        <el-button type="primary" @click="showAddDialog">新增账号</el-button>
        <el-button type="success" @click="batchCollect">批量采集</el-button>
        <el-button type="default" @click="batchDelete">批量删除</el-button>
      </div>
      <!-- 数据表格 -->
      <el-table :data="accountStore.accounts" v-loading="accountStore.loading" border>
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="序号" width="60" fixed="left" align="center">
          <template #default="{ $index }">
            {{ $index + 1 }}
          </template>
        </el-table-column>
        <el-table-column prop="nickname" label="昵称" width="150" fixed="left" />
        <el-table-column prop="platform" label="平台类型" width="100" />
        <el-table-column prop="followers_count" label="粉丝数" width="100" sortable>
          <template #default="{ row }">
            {{ addWan(row.followers_count) }}
          </template>
        </el-table-column>
        <el-table-column prop="likes_count" label="获赞数" width="100" sortable>
          <template #default="{ row }">
            {{ addWan(row.likes_count) }}
          </template>
        </el-table-column>
        <el-table-column prop="works_count" label="作品数" width="100" sortable />
        <el-table-column prop="description" label="简介" show-overflow-tooltip />
        <el-table-column prop="update_frequency" label="更新频率" width="110" sortable>
          <template #default="{ row }">
            {{ row.update_frequency ? row.update_frequency : '-' }}
          </template>
        </el-table-column>

        <el-table-column prop="collect_date" label="采集日期" width="120" sortable>
          <template #default="{ row }">
            {{ formatDate(row.collect_date) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="260" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewDetail(row.id)">查看</el-button>
            <el-button type="success" size="small" @click="collectAccount(row)">采集</el-button>
            <el-button type="warning" size="small" @click="editAccount(row)">编辑</el-button>
            <el-button type="default" size="small" @click="deleteAccount(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 新增/编辑对话框 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px" @close="resetForm">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="平台类型" prop="platform">
          <el-select v-model="form.platform" placeholder="请选择平台">
            <el-option label="抖音" value="抖音" />
            <el-option label="快手" value="快手" />
            <el-option label="小红书" value="小红书" />
          </el-select>
        </el-form-item>
        <el-form-item label="主页链接" prop="homepage_url">
          <el-input
            :rows="4"
            type="textarea"
            v-model="form.homepage_url"
            placeholder="请输入主页链接"
            clearable
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button @click="resetForm">重置</el-button>
        <el-button @click="autoFill" type="primary">粘贴</el-button>
        <el-button type="primary" @click="saveAccount">保存</el-button>
        <el-button type="success" @click="saveAndCollect">保存并执行采集</el-button>
      </template>
    </el-dialog>
    <ToTop />
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessageBox,ElLoading  } from 'element-plus'
import { useAccountStore } from '../stores/account'
import { formatDate, addWan } from '@/utils/index'
import ToTop from '../components/toTop.vue'

export default {
  name: 'AccountList',
  components: {
    ToTop
  },
  setup() {
    const router = useRouter()
    const accountStore = useAccountStore()
    const formRef = ref()

    // 查询表单
    const searchForm = reactive({
      platform: '抖音',
      nickname: '',
      min_followers: null,
      update_frequency: '',
      collect_date: '',
    })

    // 新增/编辑表单
    const form = reactive({
      platform: '抖音',
      homepage_url: '',
    })

    // 对话框状态
    const dialogVisible = ref(false)
    const dialogTitle = ref('新增账号')
    const isEdit = ref(false)
    const editId = ref(null)

    // 表单验证规则
    const rules = {
      platform: [{ required: true, message: '请选择平台类型', trigger: 'change' }],
      homepage_url: [{ required: true, message: '请输入主页链接', trigger: 'blur' }],
    }

    // 查询
    const handleSearch = () => {
      const params = {}
      Object.keys(searchForm).forEach((key) => {
        if (searchForm[key] !== '' && searchForm[key] !== null) {
          params[key] = searchForm[key]
        }
      })
      accountStore.fetchAccounts(params)
    }

    // 重置查询
    const handleReset = () => {
      Object.keys(searchForm).forEach((key) => {
        searchForm[key] = key === 'min_followers' ? null : ''
      })
      accountStore.fetchAccounts()
    }

    // 显示新增对话框
    const showAddDialog = () => {
      dialogTitle.value = '新增账号'
      isEdit.value = false
      editId.value = null
      form.platform = '抖音'
      form.homepage_url = ''
      dialogVisible.value = true
    }

    // 编辑账号
    const editAccount = (row) => {
      dialogTitle.value = '编辑账号'
      isEdit.value = true
      editId.value = row.id
      Object.assign(form, row)
      dialogVisible.value = true
    }

    // 保存账号
    const saveAccount = async () => {
      if (!formRef.value) return

      try {
        await formRef.value.validate()

        if (isEdit.value) {
          await accountStore.updateAccount(editId.value, form)
        } else {
          await accountStore.addAccount(form)
        }

        dialogVisible.value = false
      } catch (error) {
        console.error('表单验证失败:', error)
      }
    }

    // 保存并采集
    const saveAndCollect = async () => {
      if (!formRef.value) return

      try {
        await formRef.value.validate()
        const accountData = { ...form, auto_collect: true }
        // 显示加载提示
        const loading = ElLoading.service({
          lock: true,
          text: '保存并采集中...',
          background: 'rgba(0, 0, 0, 0.7)',
        })
        const success = await accountStore.addAccount(accountData)
        if (success) {
          dialogVisible.value = false
        }
        loading.close()
      } catch (error) {
        console.error('表单验证失败:', error)
      }
    }

    // 采集账号
    const collectAccount = async ({ id, nickname }) => {
      try {
        await ElMessageBox.confirm(`确定要采集【${nickname ?? '此'}】的账号基本数据吗？`, '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning',
        })
        const loading = ElLoading.service({
          lock: true,
          text: '采集中...',
          background: 'rgba(0, 0, 0, 0.7)',
        })
        await accountStore.collectAccountData(id)
        loading.close()
        await accountStore.fetchAccounts()
      } catch (error) {
        console.error('采集账号失败:', error)
      }
    }

    // 删除账号
    const deleteAccount = async (id) => {
      try {
        await ElMessageBox.confirm('确定要删除这个账号吗？', '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning',
        })

        await accountStore.deleteAccount(id)
      } catch (error) {
        console.log('🚀 ~ deleteAccount ~ error:', error)
        // 用户取消删除
      }
    }

    // 查看详情
    const viewDetail = (id) => {
      router.push(`/accounts/${id}`)
    }

    // 重置表单
    const resetForm = () => {
      if (formRef.value) {
        formRef.value.resetFields()
      }
      Object.keys(form).forEach((key) => {
        form[key] = ''
      })
    }

    // 自动填写
    const autoFill = async () => {
      // 粘贴纯文本
      const text = await navigator.clipboard.readText()
      console.log('剪贴板文本：', text)
      form.homepage_url = text
    }

    // 页面加载时获取数据
    onMounted(() => {
      accountStore.fetchAccounts()
    })

    return {
      accountStore,
      searchForm,
      form,
      dialogVisible,
      dialogTitle,
      formRef,
      rules,
      handleSearch,
      handleReset,
      showAddDialog,
      editAccount,
      saveAccount,
      saveAndCollect,
      deleteAccount,
      viewDetail,
      resetForm,
      autoFill,
      collectAccount,
      formatDate,
      addWan,
    }
  },
}
</script>

<style scoped>
.account-list {
  /* min-width: 600px;
  margin: 0 auto; */
}

.search-card {
  margin-bottom: 20px;
}

.action-card {
  margin-bottom: 20px;
}

.action-buttons {
  margin-bottom: 20px;
}
</style>
