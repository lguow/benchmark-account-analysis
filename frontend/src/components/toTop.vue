<template>
  <div class="to-top" @click="scrollToTop">
    <el-icon>↑</el-icon>
  </div>
</template>
<script setup name="ToTop">
const scrollToTop = () => {
  window.scrollTo({
    top: 0,
    behavior: 'smooth',
  })
}
</script>
<style scoped>
.to-top {
  width: 40px;
  height: 40px;
  background-color: #66a8ff;
  position: fixed;
  right: 20px;
  bottom: 20px;
  border-radius: 20px 20px 2px 2px ;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  color: #fff;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.5);
  cursor: pointer;
  transition: all 0.3s ease-in-out;
  z-index: 999;
}
.to-top:hover {
  background-color: #ff6699;
}
</style>
