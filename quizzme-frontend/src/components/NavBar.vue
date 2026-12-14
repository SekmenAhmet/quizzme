<script setup>
</script>

<template>
  <nav class="navbar">
    <router-link to="/" class="brand">Quizz<span>Me</span></router-link>
    <div class="nav-links">
      <router-link to="/" class="nav-link">Accueil</router-link>
      <router-link to="/admin" class="nav-link">Admin</router-link>
    </div>
  </nav>
</template>

<style scoped>
.navbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 14px 24px;
  background: #ffffff;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
  position: sticky;
  top: 0;
  z-index: 100;
}

.brand {
  font-size: 22px;
  font-weight: 800;
  text-decoration: none;
  color: #1e293b;
  letter-spacing: -0.02em;
}

.brand span {
  color: #6366f1;
}

.nav-links {
  display: flex;
  gap: 20px;
}

.nav-link {
  text-decoration: none;
  font-size: 14px;
  font-weight: 600;
  color: #64748b;
  padding: 6px 12px;
  border-radius: 8px;
  transition: color 0.15s ease, background 0.15s ease;
}

.nav-link:hover {
  color: #6366f1;
  background: #eef2ff;
}
</style>
