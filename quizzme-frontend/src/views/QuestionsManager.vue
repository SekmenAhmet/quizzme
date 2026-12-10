<script setup>

import ParticipationStorageService from "@/services/ParticipationStorageService.js"

const username = ParticipationStorageService.getPlayerName();

</script>

<template>
  <main class="page">
    <section class="card">
      <header class="header">
        <p class="eyebrow">Quiz en cours</p>
        <h1 class="title">Quizz<span>Me</span></h1>
        <p class="subtitle" v-if="username">
          C'est parti <strong>{{ username }}</strong>, bonne chance !
        </p>
      </header>

      <div class="question-placeholder">
        <p class="empty">Les questions arrivent bientôt...</p>
      </div>

      <router-link to="/" class="back-link">Retour à l'accueil</router-link>
    </section>
  </main>
</template>

<style scoped>
.page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
}

.card {
  width: 100%;
  max-width: 540px;
  background: #ffffff;
  border-radius: 20px;
  padding: 36px 32px;
  box-shadow: 0 20px 50px -20px rgba(79, 70, 229, 0.35);
}

.header {
  text-align: center;
  margin-bottom: 28px;
}

.eyebrow {
  margin: 0 0 8px;
  font-size: 12px;
  letter-spacing: 0.15em;
  text-transform: uppercase;
  color: #6366f1;
  font-weight: 600;
}

.title {
  margin: 0;
  font-size: 40px;
  font-weight: 800;
  letter-spacing: -0.02em;
}

.title span {
  color: #6366f1;
}

.subtitle {
  margin: 10px 0 0;
  color: #64748b;
  font-size: 15px;
}

.subtitle strong {
  color: #4f46e5;
}

.question-placeholder {
  padding: 32px 0;
}

.empty {
  text-align: center;
  color: #94a3b8;
  font-size: 14px;
}

.back-link {
  display: block;
  text-align: center;
  margin-top: 16px;
  color: #94a3b8;
  font-size: 14px;
  text-decoration: none;
  transition: color 0.15s ease;
}

.back-link:hover {
  color: #6366f1;
}
</style>
