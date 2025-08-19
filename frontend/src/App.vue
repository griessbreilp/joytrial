<script setup>
  import ProductsList from './components/ProductsList.vue'
</script>

<template>
  <div style="font-family: system-ui, sans-serif; padding: 1rem; max-width: 1000px; margin: auto;">
    <h1>🎁 Joy_</h1>
    <div style="display:grid; grid-template-columns: 1fr; gap: 1rem;">
      <ProductsList />
    </div>
  </div>
</template>

<style>
  h1 { margin-bottom: 2rem; }
  .card { border-radius: 12px; padding: 2rem; background: #1f2d2d}
  button { cursor: pointer; }
  input, select { padding: 0.4rem 0.6rem; }
  body { background: #1b2627; color: #fff; }
  button {
    background: #b3f360;
    border-radius: 5px;
    border: none;
    padding: 1rem;
    color: #0a1a06;
    width: 10rem;
    font-weight: bold;
    margin-top: 1rem;
    margin-right: 1rem;
  }
  h3 {
    color: #c4ec7f;
  }

  input[type="text"] {
    border: none;
    border-bottom: 1px solid #404e4e;
    background-color: transparent;
    color: #fff;
  }
</style>
