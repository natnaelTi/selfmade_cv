<script setup>
defineProps({
  title: { type: String, required: true },
  description: { type: String, default: '' },
  image: { type: String, default: '' },
  tags: { type: Array, default: () => [] },
  link: { type: String, default: '' },
  meta: { type: String, default: '' },
})
</script>

<template>
  <component
    :is="link ? 'a' : 'div'"
    :href="link || undefined"
    :target="link && link.startsWith('http') ? '_blank' : undefined"
    class="block p-4 bg-surface-gray-1 dark:bg-surface-gray-8 rounded-lg border border-outline-gray-2 dark:border-outline-gray-5 hover:border-outline-gray-3 dark:hover:border-outline-gray-4 transition-colors"
  >
    <img
      v-if="image"
      :src="image"
      alt=""
      class="w-full h-40 object-cover rounded-lg mb-4"
    />
    <h3 class="font-medium text-ink-gray-9 dark:text-ink-white">{{ title }}</h3>
    <p v-if="description" class="text-sm text-ink-gray-6 dark:text-ink-gray-4 mt-2 line-clamp-2">
      {{ description }}
    </p>
    <div v-if="tags.length" class="flex flex-wrap gap-1 mt-3">
      <span
        v-for="tag in tags"
        :key="tag"
        class="text-xs bg-surface-gray-2 dark:bg-surface-gray-7 text-ink-gray-6 dark:text-ink-gray-4 px-2 py-0.5 rounded"
      >
        {{ tag }}
      </span>
    </div>
    <p v-if="meta" class="text-xs text-ink-gray-5 dark:text-ink-gray-5 mt-3">{{ meta }}</p>
  </component>
</template>
