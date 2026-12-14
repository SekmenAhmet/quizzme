<script setup>
defineProps({
  scores: { type: Array, default: () => [] },
  highlightPlayer: { type: String, default: null }
});
</script>

<template>
  <div class="scoreboard">
    <h2 class="scoreboard-title">Classement</h2>

    <ul v-if="scores.length" class="scores">
      <li
        v-for="(scoreEntry, index) in scores"
        :key="index"
        class="score-row"
        :class="{ highlighted: highlightPlayer && scoreEntry.playerName === highlightPlayer }"
      >
        <span class="rank">{{ index + 1 }}</span>
        <span class="player">{{ scoreEntry.playerName }}</span>
        <span class="points">{{ scoreEntry.score }}</span>
      </li>
    </ul>

    <p v-else class="empty">Aucun score pour l'instant. Sois le premier !</p>
  </div>
</template>

<style scoped>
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

.score-row.highlighted {
  background: #eef2ff;
  border: 2px solid #6366f1;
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
</style>
