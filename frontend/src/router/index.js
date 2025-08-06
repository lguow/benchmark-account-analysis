import { createRouter, createWebHistory } from 'vue-router'
import AccountList from '../views/AccountList.vue'
import AccountDetail from '../views/AccountDetail.vue'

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
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router 