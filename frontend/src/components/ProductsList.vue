<script setup>
import { ref, onMounted, reactive } from 'vue'
import { api } from '../api'

const products = ref([])
const loading = ref(false)
const error = ref('')
const merge_mode = ref(false)
const selectedIds = reactive(new Set())
const add_facet_to = ref(null)

const new_facet = ref({
  facet_name: '',
  facet_value: '',
  variant_id: null
})

async function load() {
  loading.value = true
  error.value = ''
  try {
    const { data } = await api.get('/products')
    products.value = data
  } catch (e) {
    error.value = e?.message || 'Failed to load'
  } finally {
    loading.value = false
  }
}

function toggle_merge() {
  merge_mode.value = !merge_mode.value
  clear_highlights()
}

function select_for_merge(id) {
  if (!merge_mode.value) return
  selectedIds.has(id) ? selectedIds.delete(id) : selectedIds.add(id)
}

function clear_highlights() {
  selectedIds.clear()
}

function add_facet(variant_id) {
  add_facet_to.value = variant_id
  new_facet.value.variant_id = variant_id
}

function cancel_facet_changes(variant_id) {
  add_facet_to.value = null
  new_facet.value = { facet_name: '', facet_value: '', variant_id: null }
}

async function save_facet_changes(variant_id) {
  if (!new_facet.value.facet_name || !new_facet.value.facet_value) {
    error.value = 'Facet name and value cannot be empty'
    return
  }
  
  try {
    await api.post(`/facets`, new_facet.value)
    cancel_facet_changes(variant_id)
    load() // Reload products to reflect changes
  } catch (e) {
    error.value = e?.message || 'Failed to save facet'
  }
  
}

onMounted(load)
</script>

<template>
  <div class="card">
    <h2>Products <span v-if="merge_mode"> - Merge Mode!</span></h2>
    <p v-if="loading">Loading...</p>
    <p v-if="error" style="color:crimson">{{ error }}</p>
    <div
      class="product-container"
      v-for="p in products"
      :key="p.id"
      @click="select_for_merge(p.id)"
      :class="{ highlighted: selectedIds.has(p.id)}"
    >
      <div class="product_header"><strong style="color: #c4ec7f">{{ p.name }}</strong> ({{ p.brand }}) — <em>{{ p.product_id }}</em></div>
      <div style="font-size:.95rem;margin-top:.25rem;">
        <strong>Variants:</strong>
        <div v-for="(v, index) in p.variants" :key="v.id" style="margin:.25rem 0 0 .5rem;">
          #{{ index + 1}}
          <span v-if="v.facets?.length">—
            <ul>
              <li v-for="f in v.facets" :key="f.id" style="margin-right:.5rem;">
                {{ f.facet_name }}: {{ f.facet_value }}
              </li>
              <li v-if="add_facet_to == v.id"> 
                <input type="text" v-model="new_facet.facet_name" placeholder="Name"/>:
                <input type="text" v-model="new_facet.facet_value" placeholder="Value" v-on:keyup.enter="save_facet_changes(v.id)"/>
              </li>
            </ul>
            <button class="icon_button" @click="add_facet(v.id)" v-if="!add_facet_to || add_facet_to != v.id">
              <font-awesome-icon icon="plus" />
            </button>
            <button class="icon_button" @click="save_facet_changes(v.id)" v-if="add_facet_to == v.id">
              <font-awesome-icon icon="save" />
            </button>
            <button class="icon_button" @click="cancel_facet_changes(v.id)" v-if="add_facet_to == v.id">
              <font-awesome-icon icon="cancel" />
            </button>
          </span>
        </div>
      </div>
    </div>
    <button @click="load">Reload</button>
    <button @click="toggle_merge">Merge-Mode</button>
  </div>
</template>

<style scoped>
  .product-container {
    margin:.5rem 0;
    padding:.5rem;
    border:1px solid #404e4e;
    border-radius:8px;
    background-color: #1b2627;
  }
  .highlighted {
    border-color: #b3f360;
  }
  .product_header {
    font-size: 1.2rem;
  }
  .icon_button {
    background: none;
    border: none;
    color: #c4ec7f;
    cursor: pointer;
    padding: 0;
    width: initial;
    border-radius: 50%;
    border: 1px solid #c4ec7f;
    padding: 0.25rem;
    margin-bottom: 0.5rem;
  }
  .icon_button:hover {
    background-color: #c4ec7f;
    color: #1b2627;
  }
</style>