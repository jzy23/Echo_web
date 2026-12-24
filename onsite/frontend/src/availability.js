import { ElMessage } from 'element-plus'

export function installAvailability(api) {
  api.interceptors.request.use(config => {
    if (/submissions|job-gateway|rankings|leaderboard/.test(config.url || '')) {
      ElMessage.info('评测暂未开放')
      return Promise.reject(new Error('评测暂未开放'))
    }
    return config
  })
}

// Capture before upload widgets or existing download handlers run.
document.addEventListener('click', event => {
  const control = event.target.closest('button, a, .el-upload')
  if (!control) return
  const text = control.textContent.trim()
  const evaluation = /提交算法|提交评测|开始评测|重新评测|上传算法|选择文件|上传文件|提交审核/.test(text) || control.classList.contains('el-upload')
  if (control.classList.contains('download-button') || control.closest('.tool-download') || /下载/.test(text) || /\.(zip|rar|7z|exe|msi)([?#]|$)/i.test(control.getAttribute('href') || '') || evaluation) {
    event.preventDefault()
    event.stopImmediatePropagation()
    ElMessage.info(evaluation ? '评测暂未开放' : '暂未开放下载')
  }
}, true)
