<script setup>
import { ref, onMounted, inject } from 'vue'
import { getInvestments, getPageIntros, addInvestment } from '@/data/api'
import EditableInvestmentCard from '@/components/EditableInvestmentCard.vue'

const editMode = inject('editMode', ref(false))

const investments = ref({ private: [], public: [] })
const intro = ref('')
const loading = ref(true)
const addingInvestment = ref(false)

async function handleAddInvestment() {
  addingInvestment.value = true
  try {
    const result = await addInvestment({
      title: 'New Investment',
      type: 'Private'
    })
    if (result.status === 'success') {
      investments.value.private.unshift({
        name: result.name,
        title: 'New Investment',
        type: 'Private'
      })
    }
  } catch (e) {
    console.error('Failed to add investment:', e)
  } finally {
    addingInvestment.value = false
  }
}

function handleInvestmentUpdated(investment, updatedData) {
  const oldType = investment.type
  const newType = updatedData.type
  
  Object.assign(investment, updatedData)
  
  if (oldType !== newType) {
    const oldList = oldType === 'Private' ? investments.value.private : investments.value.public
    const newList = newType === 'Private' ? investments.value.private : investments.value.public
    const index = oldList.findIndex(i => i.name === investment.name)
    if (index !== -1) {
      oldList.splice(index, 1)
      newList.unshift(investment)
    }
  }
}

function handleInvestmentDeleted(investment) {
  const list = investment.type === 'Private' ? investments.value.private : investments.value.public
  const index = list.findIndex(i => i.name === investment.name)
  if (index !== -1) {
    list.splice(index, 1)
  }
}

onMounted(async () => {
  try {
    const [investmentsRes, introsRes] = await Promise.all([
      getInvestments(),
      getPageIntros()
    ])
    
    if (investmentsRes.status === 'success') {
      investments.value = investmentsRes.data
    }
    
    if (introsRes.status === 'success') {
      intro.value = introsRes.data.investments || ''
    }
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div class="pt-12">
    <h1 class="text-2xl font-bold mb-4" style="font-family: var(--font-heading); color: var(--text-primary);">
      Investments
    </h1>
    <div v-if="intro" class="text-sm mb-14 leading-relaxed prose-content" style="color: var(--text-secondary);" v-html="intro"></div>
    
    <!-- Add New Button -->
    <button
      v-if="editMode"
      @click="handleAddInvestment"
      :disabled="addingInvestment"
      class="w-full py-3 mb-6 rounded-lg border-2 border-dashed text-xs font-medium transition-colors hover:border-solid"
      style="border-color: var(--border-color); color: var(--text-muted);"
    >
      <svg class="w-4 h-4 inline-block mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
      </svg>
      {{ addingInvestment ? 'Adding...' : 'Add New Investment' }}
    </button>
    
    <div v-if="loading" class="text-center py-10" style="color: var(--text-muted);">Loading...</div>
    
    <div v-else>
      <section v-if="investments.private.length" class="mb-8">
        <h2 class="text-sm font-semibold mb-3 uppercase tracking-wider" style="color: var(--text-muted);">
          Private
        </h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <template v-for="inv in investments.private" :key="inv.name">
            <EditableInvestmentCard
              v-if="editMode"
              :investment="inv"
              @updated="handleInvestmentUpdated(inv, $event)"
              @deleted="handleInvestmentDeleted(inv)"
            />
            <a
              v-else
              :href="inv.website || '#'"
              :target="inv.website ? '_blank' : '_self'"
              class="card p-3 block hover:border-[var(--text-muted)] transition-colors group"
              :class="{ 'cursor-default': !inv.website }"
            >
              <div class="flex items-center gap-2 mb-2">
                <img
                  v-if="inv.logo"
                  :src="inv.logo"
                  alt=""
                  class="w-8 h-8 rounded object-cover"
                />
                <div 
                  v-else
                  class="w-8 h-8 rounded flex items-center justify-center text-xs font-bold"
                  style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                >
                  {{ inv.title?.charAt(0) }}
                </div>
                <h3 class="text-sm font-medium flex-1" style="color: var(--text-primary);">{{ inv.title }}</h3>
                <!-- External link icon -->
                <svg 
                  v-if="inv.website" 
                  class="w-3.5 h-3.5 opacity-0 group-hover:opacity-100 transition-opacity" 
                  fill="none" 
                  stroke="currentColor" 
                  viewBox="0 0 24 24"
                  style="color: var(--text-muted);"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
              </div>
              <p class="text-xs" style="color: var(--text-secondary);">{{ inv.description }}</p>
            </a>
          </template>
        </div>
      </section>
      
      <section v-if="investments.public.length">
        <h2 class="text-sm font-semibold mb-3 uppercase tracking-wider" style="color: var(--text-muted);">
          Public
        </h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3">
          <template v-for="inv in investments.public" :key="inv.name">
            <EditableInvestmentCard
              v-if="editMode"
              :investment="inv"
              @updated="handleInvestmentUpdated(inv, $event)"
              @deleted="handleInvestmentDeleted(inv)"
            />
            <a
              v-else
              :href="inv.website || '#'"
              :target="inv.website ? '_blank' : '_self'"
              class="card p-3 block hover:border-[var(--text-muted)] transition-colors group"
              :class="{ 'cursor-default': !inv.website }"
            >
              <div class="flex items-center gap-2 mb-2">
                <img
                  v-if="inv.logo"
                  :src="inv.logo"
                  alt=""
                  class="w-8 h-8 rounded object-cover"
                />
                <div 
                  v-else
                  class="w-8 h-8 rounded flex items-center justify-center text-xs font-bold"
                  style="background-color: var(--bg-tertiary); color: var(--text-muted);"
                >
                  {{ inv.title?.charAt(0) }}
                </div>
                <h3 class="text-sm font-medium flex-1" style="color: var(--text-primary);">{{ inv.title }}</h3>
                <!-- External link icon -->
                <svg 
                  v-if="inv.website" 
                  class="w-3.5 h-3.5 opacity-0 group-hover:opacity-100 transition-opacity" 
                  fill="none" 
                  stroke="currentColor" 
                  viewBox="0 0 24 24"
                  style="color: var(--text-muted);"
                >
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14" />
                </svg>
              </div>
              <p class="text-xs" style="color: var(--text-secondary);">{{ inv.description }}</p>
            </a>
          </template>
        </div>
      </section>
      
      <p v-if="!investments.private.length && !investments.public.length" class="text-sm" style="color: var(--text-muted);">
        No investments yet.
      </p>
    </div>
  </div>
</template>

<style scoped>
.prose-content :deep(p) {
  margin-bottom: 0.75rem;
}
.prose-content :deep(p:last-child) {
  margin-bottom: 0;
}
.prose-content :deep(a) {
  color: var(--text-primary);
  text-decoration: underline;
}
</style>
