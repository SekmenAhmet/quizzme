<script setup>
import { ref, onMounted } from 'vue';
import quizApiService from "@/services/QuizApiService";
import { useRouter } from 'vue-router';

const router = useRouter();
const token = window.localStorage.getItem("adminToken");
const questions = ref([]);
const totalQuestions = ref(0);

const showForm = ref(false);
const editingId = ref(null);
const formTitle = ref("");
const formImage = ref("");
const formPosition = ref(1);
const formAnswers = ref([
  { text: "", isCorrect: true },
  { text: "", isCorrect: false },
  { text: "", isCorrect: false },
  { text: "", isCorrect: false },
]);

function resetForm() {
  editingId.value = null;
  formTitle.value = "";
  formImage.value = "";
  formPosition.value = totalQuestions.value + 1;
  formAnswers.value = [
    { text: "", isCorrect: true },
    { text: "", isCorrect: false },
    { text: "", isCorrect: false },
    { text: "", isCorrect: false },
  ];
  showForm.value = false;
}

async function loadQuestions() {
  const info = await quizApiService.getQuizInfo();
  if (info) {
    totalQuestions.value = info.data.size;
    const loaded = [];
    for (let i = 1; i <= info.data.size; i++) {
      const res = await quizApiService.getQuestion(i);
      if (res) loaded.push(res.data);
    }
    questions.value = loaded;
  }
}

function openNewForm() {
  resetForm();
  formPosition.value = totalQuestions.value + 1;
  showForm.value = true;
}

async function openEditForm(question) {
  editingId.value = question.position;
  formTitle.value = question.title;
  formImage.value = question.image || "";
  formPosition.value = question.position;
  formAnswers.value = question.possibleAnswers.map(a => ({ ...a }));
  showForm.value = true;
}

function setCorrectAnswer(index) {
  formAnswers.value.forEach((a, i) => {
    a.isCorrect = i === index;
  });
}

async function saveQuestion() {
  const data = {
    title: formTitle.value,
    image: formImage.value || null,
    position: formPosition.value,
    possibleAnswers: formAnswers.value,
  };

  if (editingId.value) {
    await quizApiService.updateQuestion(token, editingId.value, data);
  } else {
    await quizApiService.createQuestion(token, data);
  }

  resetForm();
  await loadQuestions();
}

async function deleteQuestion(questionId) {
  await quizApiService.deleteQuestion(token, questionId);
  await loadQuestions();
}

onMounted(async () => {
  if (!token) {
    router.push('/admin');
    return;
  }
  await loadQuestions();
});
</script>

<template>
  <main class="page">
    <section class="card">
      <header class="header">
        <p class="eyebrow">Administration</p>
        <h1 class="title">Gestion des <span>questions</span></h1>
        <p class="subtitle">{{ totalQuestions }} question(s) dans le quiz</p>
      </header>

      <!-- Liste des questions -->
      <div class="questions-list">
        <div
          v-for="question in questions"
          :key="question.position"
          class="question-row"
        >
          <div class="question-info">
            <span class="question-pos">{{ question.position }}</span>
            <span class="question-title">{{ question.title }}</span>
          </div>
          <div class="question-actions">
            <button class="btn-edit" @click="openEditForm(question)">Modifier</button>
            <button class="btn-delete" @click="deleteQuestion(question.position)">Supprimer</button>
          </div>
        </div>

        <p v-if="!questions.length" class="empty">Aucune question pour l'instant.</p>
      </div>

      <!-- Bouton ajouter -->
      <button v-if="!showForm" class="cta" @click="openNewForm">
        Ajouter une question
      </button>

      <!-- Formulaire ajout / modification -->
      <div v-if="showForm" class="form">
        <h2 class="form-title">
          {{ editingId ? 'Modifier la question' : 'Nouvelle question' }}
        </h2>

        <div class="form-group">
          <label class="label">Intitulé</label>
          <input type="text" class="input" v-model="formTitle" placeholder="Entrez la question" />
        </div>

        <div class="form-group">
          <label class="label">Image (base64 ou URL, optionnel)</label>
          <input type="text" class="input" v-model="formImage" placeholder="Laisser vide si pas d'image" />
        </div>

        <div class="form-group">
          <label class="label">Position</label>
          <input type="number" class="input" v-model.number="formPosition" min="1" />
        </div>

        <div class="form-group">
          <label class="label">Réponses (cliquez sur le cercle pour la bonne réponse)</label>
          <div
            v-for="(answer, index) in formAnswers"
            :key="index"
            class="answer-row"
          >
            <button
              type="button"
              class="correct-toggle"
              :class="{ active: answer.isCorrect }"
              @click="setCorrectAnswer(index)"
            >
              {{ String.fromCharCode(65 + index) }}
            </button>
            <input
              type="text"
              class="input answer-input"
              v-model="answer.text"
              :placeholder="'Réponse ' + String.fromCharCode(65 + index)"
            />
          </div>
        </div>

        <div class="form-buttons">
          <button class="cta" @click="saveQuestion">
            {{ editingId ? 'Enregistrer' : 'Ajouter' }}
          </button>
          <button class="btn-cancel" @click="resetForm">Annuler</button>
        </div>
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
  max-width: 600px;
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
  font-size: 32px;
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

.questions-list {
  margin-bottom: 24px;
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.question-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 12px 14px;
  background: #f8fafc;
  border-radius: 12px;
}

.question-info {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 1;
  min-width: 0;
}

.question-pos {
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

.question-title {
  font-weight: 500;
  font-size: 14px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.question-actions {
  display: flex;
  gap: 6px;
  flex-shrink: 0;
}

.btn-edit, .btn-delete {
  padding: 6px 12px;
  border: none;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  transition: background 0.15s ease;
}

.btn-edit {
  background: #eef2ff;
  color: #6366f1;
}

.btn-edit:hover {
  background: #c7d2fe;
}

.btn-delete {
  background: #fef2f2;
  color: #ef4444;
}

.btn-delete:hover {
  background: #fecaca;
}

.empty {
  text-align: center;
  color: #94a3b8;
  font-size: 14px;
  padding: 16px 0;
}

.form {
  margin-bottom: 24px;
  padding: 24px;
  background: #f8fafc;
  border-radius: 16px;
}

.form-title {
  font-size: 18px;
  font-weight: 700;
  margin: 0 0 20px;
  color: #1e293b;
}

.form-group {
  margin-bottom: 16px;
}

.label {
  display: block;
  font-size: 13px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #94a3b8;
  margin-bottom: 8px;
}

.input {
  width: 100%;
  padding: 10px 12px;
  border: 2px solid #e2e8f0;
  border-radius: 10px;
  font-size: 14px;
  font-family: inherit;
  color: #1e293b;
  outline: none;
  transition: border-color 0.15s ease;
}

.input:focus {
  border-color: #6366f1;
}

.answer-row {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 8px;
}

.answer-input {
  flex: 1;
}

.correct-toggle {
  flex-shrink: 0;
  width: 30px;
  height: 30px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  border: 2px solid #e2e8f0;
  background: #fff;
  color: #94a3b8;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s ease;
}

.correct-toggle.active {
  border-color: #6366f1;
  background: #6366f1;
  color: #fff;
}

.form-buttons {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.cta {
  display: block;
  width: 100%;
  text-align: center;
  padding: 14px 20px;
  border: none;
  border-radius: 12px;
  background: #6366f1;
  color: #fff;
  font-weight: 700;
  font-size: 16px;
  font-family: inherit;
  cursor: pointer;
  box-shadow: 0 10px 20px -8px rgba(99, 102, 241, 0.7);
  transition: transform 0.15s ease, box-shadow 0.15s ease;
}

.cta:hover {
  transform: translateY(-2px);
  box-shadow: 0 14px 26px -8px rgba(99, 102, 241, 0.75);
}

.btn-cancel {
  display: block;
  width: 100%;
  text-align: center;
  padding: 14px 20px;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  background: #fff;
  color: #64748b;
  font-weight: 700;
  font-size: 16px;
  font-family: inherit;
  cursor: pointer;
  transition: border-color 0.15s ease;
}

.btn-cancel:hover {
  border-color: #94a3b8;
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
