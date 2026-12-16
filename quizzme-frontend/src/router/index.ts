import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '@/views/HomePage.vue'
import NewQuizPage from '@/views/NewQuizPage.vue'
import QuestionsManager from '@/views/QuestionsManager.vue'
import ScorePage from '@/views/ScorePage.vue'
import AdminLoginPage from '@/views/AdminLoginPage.vue'
import AdminQuestionsPage from '@/views/AdminQuestionsPage.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/",
      name: "HomePage",
      component: HomePage,
    },
    {
      path: "/new-quiz",
      name: "NewQuizPage",
      component: NewQuizPage,
    },
    {
      path: "/questions",
      name: "questions",
      component: QuestionsManager,
    },
    {
      path: "/score",
      name: "ScorePage",
      component: ScorePage,
    },
    {
      path: "/admin",
      name: "AdminLogin",
      component: AdminLoginPage,
    },
    {
      path: "/admin/questions",
      name: "AdminQuestions",
      component: AdminQuestionsPage,
    },
  ],
})

export default router
