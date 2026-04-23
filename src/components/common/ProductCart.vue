<template>
  <div class="grid grid-cols-4 items-center py-4 border-b border-gray-200">
    <div class="flex items-center gap-4">
      <img :src="image || ''" class="w-20 h-20 rounded-lg object-cover" alt="Producto">
      <div>
        <h3 class="font-bold">{{ name || 'Sin nombre' }}</h3>
        <p class="text-sm text-gray-500">{{ description || 'Sin descripción' }}</p>
      </div>
    </div>

    <div class="flex items-center">
      <button @click="decrementQuantity(id)" class="px-2 py-1 bg-gray-200 rounded-lg">-</button>
      <span class="mx-4">{{ quantity || 0 }}</span>
      <button @click="incrementQuantity(id)" class="px-2 py-1 bg-gray-200 rounded-lg">+</button>
    </div>

    <div class="">
      <span>${{ (price ? price.toFixed(2) : '0.00') }}</span>
    </div>

    <div class="">
      <span>${{ ((price || 0) * (quantity || 0)).toFixed(2) }}</span>
    </div>
  </div>
</template>

<script setup>
import { incrementQuantity, decrementQuantity } from '@/stores/cart';

defineProps({
  id: {
    type: Number,
    default: 0
  },
  image: {
    type: String,
    default: ''
  },
  name: {
    type: String,
    default: ''
  },
  description: {
    type: String,
    default: ''
  },
  price: {
    type: Number,
    default: 0
  },
  quantity: {
    type: Number,
    default: 0
  }
});
</script>