<template>
  <div>
    <h1>用户信息</h1>
    <div v-if="loading">加载中...</div>
    <div v-else>
      <p>ID: {{ user.id }}</p>
      <p>用户名: {{ user.username }}</p>
      <p>邮箱: {{ user.email }}</p>
      <p>创建时间: {{ user.created_at }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { getUser } from '../api/auth';

const user = ref(null);
const loading = ref(true);

onMounted(async () => {
  try {
    const response = await getUser();
    user.value = response.data;
  } catch (error) {
    alert('获取用户信息失败');
    console.error(error);
  } finally {
    loading.value = false;
  }
});
</script>