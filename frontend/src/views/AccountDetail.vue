<template>
  <div class="account-detail">

    <!-- 账号详情 -->
    <el-card class="detail-card" v-if="accountStore.currentAccount">
      <template #header>
        <div class="card-header">
          <span>账号详情</span>
          <div class="top-bar">
            <!-- <el-button type="primary" @click="collectData">执行采集</el-button> -->
            <!-- 返回按钮 -->
            <el-button type="primary" @click="$router.go(-1)">返回</el-button>
          </div>
        </div>
      </template>

      <el-descriptions :column="2" border label-width="80px">
        <el-descriptions-item label="平台类型" min-width="120px">
          {{ accountStore.currentAccount.platform }}
        </el-descriptions-item>
        <el-descriptions-item label="昵称" min-width="120px">{{
          accountStore.currentAccount.nickname || '未采集'
        }}</el-descriptions-item>
        <el-descriptions-item label="粉丝数" min-width="120px">{{
          addWan(accountStore.currentAccount.followers_count) || '未采集'
        }}</el-descriptions-item>
        <el-descriptions-item label="获赞数" min-width="120px">{{
          addWan(accountStore.currentAccount.likes_count) || '未采集'
        }}</el-descriptions-item>
        <el-descriptions-item label="作品数" min-width="120px">{{
          accountStore.currentAccount.works_count || '未采集'
        }}</el-descriptions-item>
        <el-descriptions-item label="更新频率" min-width="120px">{{
          accountStore.currentAccount.update_frequency || '未采集'
        }}</el-descriptions-item>
        <el-descriptions-item label="采集日期" min-width="120px">{{
          formatDateTime(accountStore.currentAccount.collect_date) || '未采集'
        }}</el-descriptions-item>
        <el-descriptions-item label="主页链接" min-width="120px">
          <el-link :href="accountStore.currentAccount.homepage_url" target="_blank" type="primary">
            {{ accountStore.currentAccount.homepage_url }}
          </el-link>
        </el-descriptions-item>
        <el-descriptions-item label="简介" :span="2">
          {{ accountStore.currentAccount.description || '未采集' }}
        </el-descriptions-item>
      </el-descriptions>
    </el-card>

    <!-- 内容列表 -->
    <el-card class="content-card">
      <template #header>
        <div class="card-header">
          <span>内容详情列表</span>
          <div>
            <el-button type="default" @click="batchDelete">批量删除</el-button>
            <el-button type="success" @click="batchCollectContent">批量采集</el-button>
            <el-button type="danger" @click="batchAnalyze">批量AI分析</el-button>
            <!-- <el-button type="danger" @click="batchRewrite">批量AI仿写</el-button> -->
          </div>
        </div>
      </template>

      <el-table @selection-change="handleSelectionChange" :data="accountStore.contents" border>
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="title" label="标题" width="200" show-overflow-tooltip>
          <template #default="{ row }">
            <a :href="row.content_url" target="_blank">{{ row.title }}</a>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="简介" show-overflow-tooltip />
        <el-table-column prop="content_text" label="文案" show-overflow-tooltip />
        <el-table-column prop="likes_count" label="点赞数" width="100" sortable >
          <template #default="{ row }">
            {{ addWan(row.likes_count) }}
          </template>
        </el-table-column>
        <el-table-column prop="comments_count" label="评论数" width="100" sortable >
          <template #default="{ row }">
            {{ addWan(row.comments_count) }}
          </template>
        </el-table-column>
        <el-table-column prop="collects_count" label="收藏数" width="100" sortable >
          <template #default="{ row }">
            {{ addWan(row.collects_count) }}
          </template>
        </el-table-column>
        <el-table-column prop="shares_count" label="转发数" width="100" sortable >
          <template #default="{ row }">
            {{ addWan(row.shares_count) }}
          </template>
        </el-table-column>
        <el-table-column prop="publish_time" label="发布时间" width="150" sortable>
          <template #default="{ row }">
            {{ formatDateTime(row.publish_time) }}
          </template>
        </el-table-column>
        <!-- 爆款原因分析 -->
        <el-table-column prop="viral_reason_analysis" label="爆款原因分析" width="200" show-overflow-tooltip />
        <!-- <el-table-column prop="is_analysis" label="是否已AI分析" width="110">
          <template #default="{ row }">
            <el-tag :type="row.is_analysis ? 'success' : 'warning'">
              {{ row.is_analysis ? '已分析' : '未分析' }}
            </el-tag>
          </template>
        </el-table-column> -->
        <el-table-column label="操作" width="330" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewContentDetail(row)">查看</el-button>
            <el-button type="success" size="small" @click="collectContent(row.id)">采集</el-button>
            <el-button type="danger" size="small" @click="analyzeContent(row.id)">AI分析</el-button>
            <!-- <el-button type="danger" size="small" @click="viewRewrite(row)">AI仿写</el-button> -->
            <el-button type="warning" size="small" @click="editContent(row)">编辑</el-button>
            <el-button type="default" size="small" @click="deleteContent(row.id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 内容详情对话框 -->
    <el-dialog v-model="contentDialogVisible" title="内容详情" width="90%">
      <el-descriptions :column="1" border v-if="currentContent">
        <el-descriptions-item label="标题">{{ currentContent.title }}</el-descriptions-item>
        <el-descriptions-item label="简介">{{ currentContent.description }}</el-descriptions-item>
        <el-descriptions-item label="文案">{{ currentContent.content_text }}</el-descriptions-item>
        <!-- <el-descriptions-item label="点赞数">{{ currentContent.likes_count }}</el-descriptions-item>
        <el-descriptions-item label="评论数">{{
          currentContent.comments_count
          }}</el-descriptions-item>
        <el-descriptions-item label="收藏数">{{
          currentContent.collects_count
          }}</el-descriptions-item>
        <el-descriptions-item label="转发数">{{
          currentContent.shares_count
          }}</el-descriptions-item>
        <el-descriptions-item label="发布时间">{{
          formatDateTime(currentContent.publish_time)
          }}</el-descriptions-item> -->
        <el-descriptions-item label="内容链接">
          <el-link :href="currentContent.content_url" target="_blank" type="primary" v-if="currentContent.content_url">
            {{ currentContent.content_url }}
          </el-link>
          <span v-else>无链接</span>
        </el-descriptions-item>
        <el-descriptions-item label="爆款原因分析">
          <div v-if="currentContent.viral_reason_analysis" class="analysis-content">
            {{ currentContent.viral_reason_analysis }}
          </div>
          <div v-else>
            <el-button type="primary" size="small" @click="analyzeContent(currentContent.id)">
              执行AI分析
            </el-button>
          </div>
        </el-descriptions-item>
      </el-descriptions>
    </el-dialog>

    <!-- 编辑内容对话框 -->
    <el-dialog v-model="editDialogVisible" title="编辑内容" width="90%">
      <el-form :model="editForm" :rules="editRules" ref="editFormRef" label-width="100px">
        <el-form-item label="标题" prop="title">
          <el-input v-model="editForm.title" />
        </el-form-item>
        <el-form-item label="简介" prop="description">
          <el-input v-model="editForm.description" />
        </el-form-item>
        <el-form-item label="文案" prop="content_text">
          <el-input v-model="editForm.content_text" type="textarea" :rows="4" />
        </el-form-item>
        <el-form-item label="点赞数" prop="likes_count">
          <el-input-number v-model="editForm.likes_count" :min="0" />
        </el-form-item>
        <el-form-item label="评论数" prop="comments_count">
          <el-input-number v-model="editForm.comments_count" :min="0" />
        </el-form-item>
        <el-form-item label="收藏数" prop="collects_count">
          <el-input-number v-model="editForm.collects_count" :min="0" />
        </el-form-item>
        <el-form-item label="转发数" prop="shares_count">
          <el-input-number v-model="editForm.shares_count" :min="0" />
        </el-form-item>
        <el-form-item label="内容链接" prop="content_url">
          <el-input v-model="editForm.content_url" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveContent">保存</el-button>
      </template>
    </el-dialog>
    <ToTop />
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
// import { useRoute } from 'vue-router'
import { ElMessage, ElMessageBox, ElLoading } from 'element-plus'
import { useAccountStore } from '../stores/account'
import { formatDateTime, addWan } from '@/utils/index'
import ToTop from '../components/toTop.vue'

export default {
  name: 'AccountDetail',
  components:{
    ToTop
  },
  props: {
    id: {
      type: [String, Number],
      required: true,
    },
  },
  setup(props) {
    // const route = useRoute()
    const accountStore = useAccountStore()
    const editFormRef = ref()
    const selectedContents = ref([])

    // 对话框状态
    const contentDialogVisible = ref(false)
    const editDialogVisible = ref(false)
    const currentContent = ref(null)
    const editForm = reactive({
      title: '',
      content_text: '',
      likes_count: 0,
      comments_count: 0,
      collects_count: 0,
      shares_count: 0,
      content_url: '',
    })

    // 编辑表单验证规则
    const editRules = {
      title: [{ required: true, message: '请输入标题', trigger: 'blur' }],
      content_text: [{ required: true, message: '请输入文案', trigger: 'blur' }],
    }

    // 执行采集
    const collectData = async () => {
      await accountStore.collectAccountData(props.id)
    }

    // 查看内容详情
    const viewContentDetail = (content) => {
      currentContent.value = content
      contentDialogVisible.value = true
    }

    // 编辑内容
    const editContent = (content) => {
      Object.assign(editForm, content)
      editDialogVisible.value = true
    }

    // 保存内容
    const saveContent = async () => {
      if (!editFormRef.value) return

      try {
        await editFormRef.value.validate()
        // 这里需要实现更新内容的API调用
        ElMessage.success('保存成功')
        editDialogVisible.value = false
        await accountStore.fetchAccountContents(props.id)
      } catch (error) {
        console.error('表单验证失败:', error)
      }
    }

    // 删除内容
    const deleteContent = async (id) => {
      try {
        await ElMessageBox.confirm('确定要删除这个内容吗？', '提示', {
          confirmButtonText: '确定',
          cancelButtonText: '取消',
          type: 'warning',
        })

        // 这里需要实现删除内容的API调用
        await accountStore.deleteContent(id)
        await accountStore.fetchAccountContents(props.id)
      } catch (error) {
        // 用户取消删除
      }
    }

    // AI分析内容
    const analyzeContent = async (id) => {
      const loading = ElLoading.service({
        lock: true,
        text: '分析中...',
        background: 'rgba(0, 0, 0, 0.7)',
      })
      try {
        await accountStore.analyzeContent(id)
        // 重新获取内容列表以更新分析结果
        await accountStore.fetchAccountContents(props.id)
        loading.close()
      } catch (error) {
        loading.close()
        console.log("🚀 ~ analyzeContent ~ error:", error)
        ElMessage.error('分析失败')
      }

    }
    // 采集内容
    const collectContent = async (id) => {
      const loading = ElLoading.service({
        lock: true,
        text: '采集中...',
        background: 'rgba(0, 0, 0, 0.7)',
      })
      try {
        await accountStore.collectContentData(id)
        // 重新获取内容列表以更新采集结果
        await accountStore.fetchAccountContents(props.id)
        loading.close()
      } catch (error) {
        loading.close()
        console.log("🚀 ~ collectContent ~ error:", error)
        ElMessage.error('采集失败')
      }
    }
    // 批量采集内容
    const batchCollectContent = async () => {
      const uncollectedContents = accountStore.contents.filter((c) => !c.collected)
      if (uncollectedContents.length === 0) {
        ElMessage.info('没有需要采集的内容')
        return
      }

      try {
        await accountStore.batchCollectContent(uncollectedContents.map((c) => c.id))
        ElMessage.success('批量采集成功')
        await accountStore.fetchAccountContents(props.id)
      } catch (error) {
        ElMessage.error('批量采集失败')
      }
    }
    // 批量AI分析
    const batchAnalyze = async () => {
      const unanalyzedContents = accountStore.contents.filter((c) => !c.viral_reason_analysis)
      if (unanalyzedContents.length === 0) {
        ElMessage.info('没有需要分析的内容')
        return
      }

      try {
        await ElMessageBox.confirm(
          `确定要对 ${unanalyzedContents.length} 个内容进行AI分析吗？`,
          '批量分析',
          {
            confirmButtonText: '确定',
            cancelButtonText: '取消',
            type: 'warning',
          },
        )

        for (const content of unanalyzedContents) {
          await accountStore.analyzeContent(content.id)
          // 添加延迟避免请求过于频繁
          await new Promise((resolve) => setTimeout(resolve, 2000))
        }

        await accountStore.fetchAccountContents(props.id)
        ElMessage.success('批量分析完成')
      } catch (error) {
        // 用户取消或分析失败
      }
    }

    // 页面加载时获取数据
    onMounted(async () => {
      await accountStore.fetchAccountDetail(props.id)
      await accountStore.fetchAccountContents(props.id)
    })

    // 处理选择变化
    const handleSelectionChange = (val) => {
      selectedContents.value = val
    }
    // 批量删除
    const batchDelete = async () => {
      if (selectedContents.value.length === 0) {
        ElMessage.info('请选择要删除的内容')
        return
      }
      try {
        await ElMessageBox.confirm(
          `确定要删除 ${selectedContents.value.length} 个内容吗？`,
          '批量删除',
          {
            confirmButtonText: '确定',
            cancelButtonText: '取消',
            type: 'warning',
          },
        )

        // for (const content of selectedContents.value) {
        //   await accountStore.deleteContent(content.id)
        // }
        await accountStore.batchDeleteContent(selectedContents.value.map((c) => c.id))
        await accountStore.fetchAccountContents(props.id)
        ElMessage.success('批量删除完成')
      } catch (error) {
        console.log("🚀 ~ batchDelete ~ error:", error)
        // 用户取消或删除失败
      }
    }

    return {
      selectedContents,
      accountStore,
      contentDialogVisible,
      editDialogVisible,
      currentContent,
      editForm,
      editFormRef,
      editRules,
      collectData,
      viewContentDetail,
      editContent,
      saveContent,
      deleteContent,
      analyzeContent,
      batchAnalyze,
      formatDateTime,
      addWan,
      collectContent,
      batchCollectContent,
      handleSelectionChange,
      batchDelete,
    }
  },
}
</script>

<style scoped>
.account-detail {
  /* max-width: 1200px;
  margin: 0 auto; */
}

.detail-card {
  margin-bottom: 20px;
}

.content-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.analysis-content {
  white-space: pre-wrap;
  line-height: 1.6;
  max-height: 300px;
  overflow-y: auto;
  border: 1px solid #dcdfe6;
  padding: 10px;
  border-radius: 4px;
  background-color: #f5f7fa;
}
</style>
