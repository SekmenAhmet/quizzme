<script setup>
import { ref } from 'vue';
import quizApiService from "@/services/QuizApiService";
import { useRouter } from 'vue-router';

const password = ref("");
const error = ref("");
const router = useRouter();

async function handleLogin() {
  error.value = "";
  const response = await quizApiService.login(password.value);
  if (response && response.status === 200) {
    window.localStorage.setItem("adminToken", response.data.token);
    router.push('/admin/questions');
  } else {
    error.value = "Mot de passe incorrect";
  }
}
</script>

<template>
  <main class="page">
    <section class="card">
      <header class="header">
        <p class="eyebrow">Administration</p>
        <h1 class="title">Quizz<span>Me</span></h1>
        <p class="subtitle">Connectez-vous pour gérer le quiz.</p>
      </header>

      <form @submit.prevent="handleLogin" class="form">
        <div class="form-group">
          <label class="label" for="password">Mot de passe</label>
          <input
            id="password"
            type="password"
            class="input"
            v-model="password"
            placeholder="Entrez le mot de passe"
          />
        </div>

        <p v-if="error" class="error">{{ error }}</p>

        <button type="submit" class="cta" :disabled="!password.trim()">
          Se connecter
        </button>
      </form>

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

.form {
  margin-bottom: 16px;
}

.form-group {
  margin-bottom: 20px;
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
  padding: 12px 14px;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  font-size: 16px;
  font-family: inherit;
  color: #1e293b;
  outline: none;
  transition: border-color 0.15s ease;
}

.input:focus {
  border-color: #6366f1;
}

.error {
  text-align: center;
  color: #ef4444;
  font-size: 14px;
  margin: 0 0 16px;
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
  transition: transform 0.15s ease, box-shadow 0.15s ease, opacity 0.15s ease;
}

.cta:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 14px 26px -8px rgba(99, 102, 241, 0.75);
}

.cta:disabled {
  opacity: 0.4;
  cursor: not-allowed;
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
