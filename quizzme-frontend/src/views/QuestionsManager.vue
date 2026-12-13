<script setup>
import { ref, onMounted } from 'vue';
import quizApiService from "@/services/QuizApiService";
import ParticipationStorageService from "@/services/ParticipationStorageService.js";
import QuestionDisplay from "@/components/QuestionDisplay.vue";
import { useRouter } from 'vue-router';

const router = useRouter();
const username = ParticipationStorageService.getPlayerName();
const currentQuestion = ref(null);
const currentQuestionPosition = ref(1);
const totalNumberOfQuestions = ref(0);
const answers = ref([]);

async function loadQuestionByPosition(position) {
  const response = await quizApiService.getQuestion(position);
  if (response) {
    currentQuestion.value = response.data;
    currentQuestionPosition.value = position;
  }
}

function answerClickedHandler(answerIndex) {
  answers.value.push(answerIndex);

  if (currentQuestionPosition.value < totalNumberOfQuestions.value) {
    loadQuestionByPosition(currentQuestionPosition.value + 1);
  } else {
    endQuiz();
  }
}

async function endQuiz() {
  const response = await quizApiService.submitParticipation({
    playerName: username,
    answers: answers.value
  });

  if (response) {
    ParticipationStorageService.saveParticipationScore(response.data.score);
    router.push('/score');
  }
}

onMounted(async () => {
  const quizInfo = await quizApiService.getQuizInfo();
  if (quizInfo) {
    totalNumberOfQuestions.value = quizInfo.data.size;
  }
  await loadQuestionByPosition(1);
});
</script>

<template>
  <main class="page">
    <section class="card">
      <header class="header">
        <p class="eyebrow">Quiz en cours</p>
        <h1 class="title">Quizz<span>Me</span></h1>
        <p class="subtitle" v-if="username">
          Joueur : <strong>{{ username }}</strong>
        </p>
      </header>

      <div v-if="currentQuestion" class="question-area">
        <p class="progress">
          Question {{ currentQuestionPosition }} / {{ totalNumberOfQuestions }}
        </p>
        <div class="progress-bar">
          <div
            class="progress-fill"
            :style="{ width: (currentQuestionPosition / totalNumberOfQuestions * 100) + '%' }"
          ></div>
        </div>

        <QuestionDisplay
          :question="currentQuestion"
          @answer-clicked="answerClickedHandler"
        />
      </div>

      <div v-else class="loading">
        <p class="empty">Chargement de la question...</p>
      </div>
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

.progress {
  text-align: center;
  font-size: 14px;
  font-weight: 600;
  color: #64748b;
  margin: 0 0 8px;
}

.progress-bar {
  height: 6px;
  background: #e2e8f0;
  border-radius: 3px;
  margin-bottom: 24px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: #6366f1;
  border-radius: 3px;
  transition: width 0.3s ease;
}

.question-area {
  margin-bottom: 16px;
}

.loading {
  padding: 32px 0;
}

.empty {
  text-align: center;
  color: #94a3b8;
  font-size: 14px;
}
</style>
