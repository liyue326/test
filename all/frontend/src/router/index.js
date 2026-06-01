import { createRouter, createWebHistory } from 'vue-router';
import UserInfoView from '../views/UserInfoView.vue';

const routes = [
  {
    path: '/user-info',
    name: 'UserInfo',
    component: UserInfoView,
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;