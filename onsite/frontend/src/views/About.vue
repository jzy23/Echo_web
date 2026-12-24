<template>
  <div class="about-container">
    <div class="about-header">
      <h1>关于我们</h1>
      <p class="subtitle">地外车控制算法测试平台</p>
    </div>
    
    <el-card class="about-card">
      <div class="team-section">
        <h2><el-icon><User /></el-icon> 团队介绍</h2>
        <p>我们是一支来自<strong>吉林大学汽车工程学院</strong>的学生团队，依托学院丰富的科研资源和优秀的学术氛围，专注于自动驾驶控制算法的研究与开发。团队主要成员来自车辆工程、计算机科学与技术、软件工程等多个专业，具有跨学科研究背景。</p>
        <p>吉林大学汽车工程学院是国内汽车工程领域的重要研究基地之一，拥有多个省部级重点实验室，包括：汽车仿真与控制国家重点实验室、吉林省汽车智能化与电动化重点实验室等。学院在车辆动力学、自动驾驶控制、智能交通等领域具有深厚的研究积累。</p>
        <p>平台旨在为广大学者和开发者提供一个便捷的算法测试环境，推动自动驾驶技术的发展与创新。</p>
      </div>
      
      <el-divider />
      
      <div class="team-members">
        <h2><el-icon><UserFilled /></el-icon> 核心成员</h2>
        <div class="members-grid">
          <div class="member-card">
            <el-avatar :size="80" src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png" />
            <h3>张三</h3>
            <p class="role">团队负责人</p>
            <p class="major">吉林大学 - 计算机科学与技术</p>
          </div>
          <div class="member-card">
            <el-avatar :size="80" src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png" />
            <h3>李四</h3>
            <p class="role">算法工程师</p>
            <p class="major">吉林大学 - 车辆工程</p>
          </div>
          <div class="member-card">
            <el-avatar :size="80" src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png" />
            <h3>王五</h3>
            <p class="role">前端开发</p>
            <p class="major">吉林大学 - 软件工程</p>
          </div>
        </div>
      </div>
      
      <el-divider />
      
      <div class="research-area">
        <h2><el-icon><Monitor /></el-icon> 研究方向</h2>
        <ul>
          <li>自动驾驶路径规划算法</li>
          <li>车辆动力学建模</li>
          <li>多传感器融合技术</li>
          <li>实时控制系统优化</li>
        </ul>
      </div>
      
      <el-divider />
      
      <div class="contact-section">
        <h2><el-icon><Message /></el-icon> 联系方式</h2>
        <p>如果您对我们的研究感兴趣，或有任何问题，请通过以下方式联系我们：</p>
        <div class="contact-info">
          <el-button type="primary" size="large" @click="sendEmail">
            <el-icon><Message /></el-icon> 发送邮件
          </el-button>
          <p class="email">zhangsumin@jlu.edu.cn</p>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { User, UserFilled, Monitor, Message } from '@element-plus/icons-vue'

const sendEmail = () => {
  window.location.href = 'mailto:zhangsumin@jlu.edu.cn'
}
</script>

<style scoped>
.about-container {
  max-width: 1000px;
  margin: 0 auto;
  padding: 40px 20px;
  min-height: calc(100vh - 200px);
}

.about-header {
  text-align: center;
  margin-bottom: 40px;
}

.about-header h1 {
  font-size: 36px;
  color: #2c3e50;
  margin-bottom: 10px;
}

.subtitle {
  font-size: 18px;
  color: #64748b;
}

.about-card {
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.team-section h2,
.team-members h2,
.research-area h2,
.contact-section h2 {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #2c3e50;
  font-size: 22px;
  margin-bottom: 20px;
}

.team-section p,
.contact-section p {
  font-size: 16px;
  line-height: 1.8;
  color: #4a5568;
}

.members-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 30px;
  margin-top: 20px;
}

.member-card {
  text-align: center;
  padding: 20px;
  background: #f8fafc;
  border-radius: 12px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.member-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 20px rgba(22, 93, 255, 0.15);
}

.member-card h3 {
  margin: 15px 0 5px;
  color: #2c3e50;
  font-size: 18px;
}

.member-card .role {
  color: #165dff;
  font-weight: 600;
  margin: 5px 0;
}

.member-card .major {
  color: #64748b;
  font-size: 14px;
  margin: 0;
}

.research-area ul {
  list-style: none;
  padding: 0;
}

.research-area li {
  padding: 10px 0;
  font-size: 16px;
  color: #4a5568;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  align-items: center;
  gap: 10px;
}

.research-area li:last-child {
  border-bottom: none;
}

.research-area li::before {
  content: "✓";
  color: #165dff;
  font-weight: bold;
}

.contact-section {
  text-align: center;
}

.contact-info {
  margin-top: 20px;
}

.email {
  margin-top: 15px;
  font-size: 16px;
  color: #165dff;
  font-weight: 500;
}
</style>
