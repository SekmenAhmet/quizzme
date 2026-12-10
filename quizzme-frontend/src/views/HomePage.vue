<script setup>
import { ref, onMounted } from 'vue';
import quizApiService from "@/services/QuizApiService";

const registeredScores = ref([]);

onMounted(async () => {
		console.log("Home page mounted");
        const response = await quizApiService.getQuizInfo();
        console.log(response)
        if(response){
            //console.log(response)
            registeredScores.value = response.data.scores;
        }
});
</script>

<template>
  <h1>Home page - QuizzMe</h1>

  <div v-for="scoreEntry in registeredScores" v-bind:key="scoreEntry.date">
    {{ scoreEntry.playerName }} - {{ scoreEntry.score }}
  </div>

  <router-link to="/new-quiz">Démarrer le quiz !</router-link>

</template>