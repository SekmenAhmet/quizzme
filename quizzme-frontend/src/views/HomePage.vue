<script setup>
import { ref, onMounted } from 'vue';
import quizApiService from "@/services/QuizApiService";

const registeredScores = ref([]);

onMounted(async () => {
  const response = await quizApiService.getQuizInfo();
  if (response) {
    registeredScores.value = response.data.scores;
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

      <div class="scoreboard">
        <h2 class="scoreboard-title">Classement</h2>

        <ul v-if="registeredScores.length" class="scores">
          <li
            v-for="(scoreEntry, index) in registeredScores"
            :key="index"
            class="score-row"
          >
            <span class="rank">{{ index + 1 }}</span>
            <span class="player">{{ scoreEntry.playerName }}</span>
            <span class="points">{{ scoreEntry.score }}</span>
          </li>
        </ul>

        <p v-else class="empty">Aucun score pour l'instant. Sois le premier !</p>
      </div>

      <router-link to="/new-quiz" class="cta">Démarrer le quiz</router-link>
    </section>
  </main>
</template>

<style>
body {
  margin: 0;
}
</style>

<style scoped>
.page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 24px;
  background: linear-gradient(135deg, #eef2ff 0%, #f8fafc 100%);
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  color: #1e293b;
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

.scoreboard {
  margin-bottom: 28px;
}

.scoreboard-title {
  font-size: 13px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #94a3b8;
  margin: 0 0 12px;
}

.scores {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.score-row {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 12px 14px;
  background: #f8fafc;
  border-radius: 12px;
  transition: background 0.15s ease;
}

.score-row:hover {
  background: #eef2ff;
}

.rank {
  flex-shrink: 0;
  width: 26px;
  height: 26px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  background: #6366f1;
  color: #fff;
  font-size: 13px;
  font-weight: 700;
}

.player {
  flex: 1;
  font-weight: 600;
}

.points {
  font-variant-numeric: tabular-nums;
  font-weight: 700;
  color: #4f46e5;
}

.empty {
  text-align: center;
  color: #94a3b8;
  font-size: 14px;
  padding: 16px 0;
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
