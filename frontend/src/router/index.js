import { createRouter, createWebHashHistory } from 'vue-router'
import AccountList from '../views/AccountList.vue'
import AccountDetail from '../views/AccountDetail.vue'
import Test from '../views/test.vue'

const routes = [
  {
    path: '/',
    redirect: '/accounts'
  },
  {
    path: '/accounts',
    name: 'AccountList',
    component: AccountList
  },
  {
    path: '/accounts/:id',
    name: 'AccountDetail',
    component: AccountDetail,
    props: true
  },
  {
    path: '/test',
    name: 'Test',
    component: Test
  }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})

export default router 