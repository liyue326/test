<template>
  <div class="health-view">
    <h1>健康检查</h1>
    <p>当前日期: {{ currentDate }}</p>
    <!-- 其他健康检查内容 -->
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';

const currentDate = ref('');

onMounted(() => {
  const today = new Date();
  // 去掉年月，只显示日
  currentDate.value = today.getDate();
});
</script>

<style scoped>
.health-view {
  padding: 20px;
}
</style>
