<script setup>
const props = defineProps({
  question: Object
});

const emit = defineEmits(['answer-clicked']);
</script>

<template>
  <div v-if="question" class="question">
    <h2 class="question-title">{{ question.title }}</h2>

    <img v-if="question.image" :src="question.image" class="question-image" />

    <ul class="answers">
      <li
        v-for="(answer, index) in question.possibleAnswers"
        :key="index"
        class="answer"
        @click="emit('answer-clicked', index + 1)"
      >
        <span class="answer-letter">{{ String.fromCharCode(65 + index) }}</span>
        <span class="answer-text">{{ answer.text }}</span>
      </li>
    </ul>
  </div>
</template>

<style scoped>
.question-title {
  font-size: 20px;
  font-weight: 700;
  margin: 0 0 20px;
  text-align: center;
  color: #1e293b;
}

.question-image {
  display: block;
  max-width: 100%;
  max-height: 240px;
  margin: 0 auto 20px;
  border-radius: 12px;
  object-fit: contain;
}

.answers {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.answer {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px 16px;
  background: #f8fafc;
  border: 2px solid transparent;
  border-radius: 12px;
  cursor: pointer;
  transition: background 0.15s ease, border-color 0.15s ease;
}

.answer:hover {
  background: #eef2ff;
  border-color: #6366f1;
}

.answer-letter {
  flex-shrink: 0;
  width: 30px;
  height: 30px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  background: #e2e8f0;
  color: #475569;
  font-size: 14px;
  font-weight: 700;
  transition: background 0.15s ease, color 0.15s ease;
}

.answer:hover .answer-letter {
  background: #6366f1;
  color: #fff;
}

.answer-text {
  font-size: 15px;
  font-weight: 500;
  color: #334155;
}
</style>
