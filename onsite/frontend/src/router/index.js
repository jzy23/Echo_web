import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/Home.vue')
  },
  {
    path: '/about',
    name: 'About',
    component: () => import('../views/About.vue')
  },
  {
    path: '/tools',
    name: 'Tools',
    component: () => import('../views/Tools.vue')
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue')
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue')
  },
  {
    path: '/challenges',
    name: 'Challenges',
    component: () => import('../views/Challenges.vue')
  },
  {
    path: '/challenge/:id',
    name: 'ChallengeDetail',
    component: () => import('../views/ChallengeDetail.vue')
  },
  {
    path: '/submissions',
    name: 'Submissions',
    component: () => import('../views/Submissions.vue')
  },
  {
    path: '/submission/:id',
    name: 'SubmissionDetail',
    component: () => import('../views/SubmissionDetail.vue')
  },
  {
      path: '/profile',
      name: 'UserProfile',
      component: () => import('../views/UserProfile.vue')
    },
    {
      path: '/discussion',
      name: 'Discussion',
      component: () => import('../views/Discussion.vue')
    },

  {
    path: '/news/moon-simulation',
    name: 'NewsMoonSimulation',
    component: () => import('../views/NewsDetail.vue')
  },
  {
    path: '/news/challenge-start',
    name: 'NewsChallengeStart',
    component: () => import('../views/NewsDetail.vue')
  },
  {
    path: '/admin',
    name: 'Admin',
    component: () => import('../views/Admin.vue'),
    children: [
      {
        path: 'users',
        name: 'AdminUsers',
        component: () => import('../views/admin/Users.vue')
      },
      {
        path: 'challenges',
        name: 'AdminChallenges',
        component: () => import('../views/admin/Challenges.vue')
      },
      {
        path: 'submissions',
        name: 'AdminSubmissions',
        component: () => import('../views/admin/Submissions.vue')
      },
      {
        path: 'comments',
        name: 'AdminComments',
        component: () => import('../views/admin/Comments.vue')
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  // 不需要登录的路由
  const publicRoutes = ['Login', 'Register', 'Home', 'Challenges', 'ChallengeDetail', 'Tools', 'About']
  
  // 不拦截Django管理后台的路径（只有当路径是/admin/时才拦截）
  if (to.path === '/admin/') {
    next(false) // 让浏览器直接访问该路径
    return
  }
  
  if (to.name === 'Login' || to.name === 'Register') {
    if (token) {
      next({ name: 'Home' })
    } else {
      next()
    }
  } else if (to.path.startsWith('/admin') && !token) {
    // 管理员页面需要登录
    next({ name: 'Login' })
  } else {
    next()
  }
})

export default router