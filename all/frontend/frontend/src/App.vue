<template>
  <div class="square-container">
    <div class="square"></div>
  </div>
</template>

<script setup>
// 正方形组件，仅包含一个固定大小的正方形
</script>

<style scoped>
.square-container {
  width: 100vw;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}

.square {
  width: 200px;
  height: 200px;
  background-color: #42b883;
  border: 2px solid #35495e;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.3);
}
</style>
