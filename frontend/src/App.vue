<template>
  <el-config-provider :locale="locale">
    <div id="app">
      <el-container>
        <el-header>
          <!-- <h1>对标账号数据AI采集分析系统</h1> -->
        </el-header>
        <el-row>
          <el-col :span="0">
            <el-menu>
              <el-menu-item index="1">账号列表</el-menu-item>
              <el-menu-item index="2">数据分析</el-menu-item>
            </el-menu>
          </el-col>
          <el-col :span="24">
            <el-main>
              <router-view />
            </el-main>
          </el-col>
        </el-row>
      </el-container>
    </div>
  </el-config-provider>

</template>

<script>
import { ElConfigProvider } from 'element-plus'
import zhCn from 'element-plus/dist/locale/zh-cn.mjs'
export default {
  name: 'App',

  components: {
    ElConfigProvider
  },

  data() {
    return {
      locale: zhCn
    }
  }
}
</script>

<style>
#app {
  font-family:
    'Helvetica Neue', Helvetica, 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', '微软雅黑',
    Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

.el-header {
  background-color: #409eff;
  color: white;
  text-align: center;
  line-height: 60px;
}

.el-header h1 {
  margin: 0;
  font-size: 24px;
}

.el-main {
  padding: 20px;
}
a{
  text-decoration: none;
}
</style>
