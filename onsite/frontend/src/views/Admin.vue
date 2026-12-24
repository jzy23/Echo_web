<template>
  <div class="admin-container">
    <el-container>
      <el-aside width="200px" style="background-color: #545c64; height: 100vh;">
        <div class="logo">
          <h2>后台管理</h2>
        </div>
        <el-menu
          :default-active="activeMenu"
          class="el-menu-vertical-dark"
          background-color="#545c64"
          text-color="#fff"
          active-text-color="#ffd04b"
          router
        >
          <el-menu-item index="/admin/users">
            <el-icon><User /></el-icon>
            <span>用户管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/challenges">
            <el-icon><Document /></el-icon>
            <span>赛题管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/submissions">
            <el-icon><Upload /></el-icon>
            <span>提交管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/comments">
            <el-icon><ChatDotRound /></el-icon>
            <span>留言管理</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-main>
        <router-view></router-view>
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'
import { User, Document, Upload, ChatDotRound } from '@element-plus/icons-vue'

const route = useRoute()
const activeMenu = computed(() => route.path)
</script>

<style scoped>
.admin-container {
  height: 100vh;
}

.logo {
  text-align: center;
  padding: 20px 0;
  border-bottom: 1px solid #606266;
}

.logo h2 {
  margin: 0;
  color: #fff;
  font-size: 18px;
}
</style>