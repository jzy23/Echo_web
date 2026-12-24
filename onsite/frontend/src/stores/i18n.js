import { defineStore } from 'pinia'

// 语言包
const messages = {
  zh: {
    // 导航栏
    'nav.home': '首页',
    'nav.tools': '工具中心',
    'nav.competition': '比赛中心',
    'nav.login': '登录',
    'nav.register': '注册',
    'nav.logout': '退出登录',
    'nav.userCenter': '用户中心',
    'nav.language': '中文',
    // 注册页面
    'register.title': '用户注册',
    'register.username': '用户名',
    'register.email': '邮箱',
    'register.password': '密码',
    'register.password2': '确认密码',
    'register.role': '角色',
    'register.role.user': '普通用户',
    'register.role.admin': '管理员',
    'register.submit': '注册',
    'register.reset': '重置',
    'register.hasAccount': '已有账号？去登录',
    'register.usernamePlaceholder': '请输入用户名',
    'register.emailPlaceholder': '请输入邮箱',
    'register.passwordPlaceholder': '请输入密码',
    'register.password2Placeholder': '请再次输入密码',
    'register.rolePlaceholder': '请选择角色',
    // 登录页面
    'login.title': '用户登录',
    'login.username': '用户名',
    'login.password': '密码',
    'login.submit': '登录',
    'login.hasNoAccount': '没有账号？去注册',
    'login.usernamePlaceholder': '请输入用户名',
    'login.passwordPlaceholder': '请输入密码',
    // 提示信息
    'msg.registerSuccess': '注册成功',
    'msg.registerFailed': '注册失败：',
    'msg.loginSuccess': '登录成功',
    'msg.loginFailed': '登录失败：',
    'msg.logoutSuccess': '退出登录成功',
    'msg.languageChanged': '已切换到',
    'msg.unknownError': '未知错误',
    'msg.invalidUsernamePassword': '用户名或密码错误',
    'msg.passwordNotMatch': '两次输入密码不一致'
  },
  en: {
    // 导航栏
    'nav.home': 'Home',
    'nav.tools': 'Tools',
    'nav.competition': 'Competition',
    'nav.login': 'Login',
    'nav.register': 'Register',
    'nav.logout': 'Logout',
    'nav.userCenter': 'User Center',
    'nav.language': 'English',
    // 注册页面
    'register.title': 'User Registration',
    'register.username': 'Username',
    'register.email': 'Email',
    'register.password': 'Password',
    'register.password2': 'Confirm Password',
    'register.role': 'Role',
    'register.role.user': 'User',
    'register.role.admin': 'Admin',
    'register.submit': 'Register',
    'register.reset': 'Reset',
    'register.hasAccount': 'Already have an account? Login',
    'register.usernamePlaceholder': 'Please enter username',
    'register.emailPlaceholder': 'Please enter email',
    'register.passwordPlaceholder': 'Please enter password',
    'register.password2Placeholder': 'Please enter password again',
    'register.rolePlaceholder': 'Please select role',
    // 登录页面
    'login.title': 'User Login',
    'login.username': 'Username',
    'login.password': 'Password',
    'login.submit': 'Login',
    'login.hasNoAccount': 'Don\'t have an account? Register',
    'login.usernamePlaceholder': 'Please enter username',
    'login.passwordPlaceholder': 'Please enter password',
    // 提示信息
    'msg.registerSuccess': 'Registration successful',
    'msg.registerFailed': 'Registration failed: ',
    'msg.loginSuccess': 'Login successful',
    'msg.loginFailed': 'Login failed: ',
    'msg.logoutSuccess': 'Logout successful',
    'msg.languageChanged': 'Switched to',
    'msg.unknownError': 'Unknown error',
    'msg.invalidUsernamePassword': 'Invalid username or password',
    'msg.passwordNotMatch': 'Passwords do not match'
  }
}

export const useI18nStore = defineStore('i18n', {
  state: () => ({
    currentLanguage: localStorage.getItem('language') || 'zh',
    messages
  }),
  actions: {
    // 切换语言
    setLanguage(lang) {
      this.currentLanguage = lang
      localStorage.setItem('language', lang)
    },
    // 获取翻译
    t(key) {
      return this.messages[this.currentLanguage][key] || key
    }
  }
})
