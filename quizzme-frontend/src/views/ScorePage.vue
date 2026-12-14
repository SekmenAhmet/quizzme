<script setup>
import { ref, onMounted } from 'vue';
import quizApiService from "@/services/QuizApiService";
import ParticipationStorageService from "@/services/ParticipationStorageService.js";
import ScoreBoard from "@/components/ScoreBoard.vue";

const playerName = ParticipationStorageService.getPlayerName();
const playerScore = Number(ParticipationStorageService.getParticipationScore());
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
        <p class="eyebrow">Résultat</p>
        <h1 class="title">Quizz<span>Me</span></h1>
      </header>

      <div class="result">
        <p class="result-label">{{ playerName }}, ton score :</p>
        <p class="result-score">{{ playerScore }}</p>
      </div>

      <ScoreBoard :scores="registeredScores" :highlightPlayer="playerName" />

      <router-link to="/" class="cta">Retour à l'accueil</router-link>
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

.result {
  text-align: center;
  margin-bottom: 28px;
  padding: 24px;
  background: #eef2ff;
  border-radius: 16px;
}

.result-label {
  margin: 0 0 8px;
  color: #64748b;
  font-size: 15px;
}

.result-score {
  margin: 0;
  font-size: 56px;
  font-weight: 800;
  color: #4f46e5;
  line-height: 1;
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
