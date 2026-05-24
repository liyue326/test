<template>
  <div class="health-container">
    <h2>健康检查</h2>
    <p>当前日期: {{ currentDate }}</p>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const currentDate = ref(new Date().toLocaleDateString());
</script>

<style scoped>
.health-container {
  max-width: 600px;
  margin: 50px auto;
  padding: 20px;
  border: 1px solid #ccc;
  border-radius: 8px;
}
</style>
