<script setup>
import { ref, onMounted } from 'vue';
import quizApiService from "@/services/QuizApiService";
import ScoreBoard from "@/components/ScoreBoard.vue";

const registeredScores = ref([]);

onMounted(async () => {
  const response = await quizApiService.getQuizInfo();
  if (response) {
    registeredScores.value = response.data.scores
      .slice()
      .sort((a, b) => b.score - a.score);
  }
});
</script>

<template>
  <main class="page">
    <section class="card">
      <header class="header">
        <p class="eyebrow">Quiz en ligne</p>
        <h1 class="title">Quizz<span>Me</span></h1>
        <p class="subtitle">Teste tes connaissances et grimpe dans le classement.</p>
      </header>

      <ScoreBoard :scores="registeredScores" />

      <router-link to="/new-quiz" class="cta">Démarrer le quiz</router-link>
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
  max-width: 440px;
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

.cta {
  display: block;
  text-align: center;
  text-decoration: none;
  padding: 14px 20px;
  border-radius: 12px;
  background: #6366f1;
  color: #fff;
  font-weight: 700;
  font-size: 16px;
  margin-top: 24px;
  box-shadow: 0 10px 20px -8px rgba(99, 102, 241, 0.7);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.cta:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 26px -8px rgba(99, 102, 241, 0.75);
}

.cta:active {
  transform: translateY(0);
}
</style>
