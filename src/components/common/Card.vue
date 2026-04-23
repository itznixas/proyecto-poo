<template>
  <div class="flex flex-col gap-3 group">

    <!-- Imagen -->
    <div class="relative overflow-hidden rounded-xl bg-gray-100 dark:bg-gray-800 aspect-square">
      <img
        :src="image"
        :alt="name"
        class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105"
      />
      <!-- Badge precio encima -->
      <span class="absolute top-3 right-3 bg-white dark:bg-gray-900 text-[#D85A30] text-xs font-semibold px-2.5 py-1 rounded-full shadow-sm">
        ${{ price }}
      </span>
    </div>

    <!-- Info -->
    <div class="flex flex-col gap-1.5 px-0.5">
      <div class="flex items-start justify-between gap-2">
        <h3 class="font-serif text-base font-semibold text-gray-900 dark:text-white leading-tight">
          {{ name || 'Sin nombre' }}
        </h3>
        <span class="text-[#D85A30] font-semibold text-sm whitespace-nowrap">
          ${{ price }}
        </span>
      </div>
      <p class="text-xs text-gray-500 dark:text-gray-400 leading-relaxed line-clamp-2">
        {{ description || 'Sin descripción' }}
      </p>
    </div>

    <!-- Acciones -->
    <div class="flex items-center gap-2 mt-auto px-0.5">

      <!-- Cantidad -->
      <div class="flex items-center border border-black/10 dark:border-white/10 rounded-full overflow-hidden">
        <button
          @click="decreaseQuantity"
          class="w-8 h-8 flex items-center justify-center text-gray-500 hover:text-gray-900 dark:hover:text-white hover:bg-gray-100 dark:hover:bg-white/10 transition-colors text-sm font-medium"
        >
          −
        </button>
        <span class="w-7 text-center text-sm font-medium text-gray-900 dark:text-white">
          {{ quantity }}
        </span>
        <button
          @click="increaseQuantity"
          class="w-8 h-8 flex items-center justify-center text-gray-500 hover:text-gray-900 dark:hover:text-white hover:bg-gray-100 dark:hover:bg-white/10 transition-colors text-sm font-medium"
        >
          +
        </button>
      </div>

      <!-- Botón añadir -->
      <button
        @click="addToCart"
        class="flex-1 flex items-center justify-center gap-2 bg-gray-900 dark:bg-white hover:bg-[#D85A30] dark:hover:bg-[#D85A30] text-white dark:text-gray-900 dark:hover:text-white text-xs font-semibold py-2 px-4 rounded-full transition-all duration-200 group/btn"
      >
        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
          <path d="M6 2L3 6v14a2 2 0 002 2h14a2 2 0 002-2V6l-3-4z"/>
          <line x1="3" y1="6" x2="21" y2="6"/>
          <path d="M16 10a4 4 0 01-8 0"/>
        </svg>
        {{ isAddingToCart ? 'Añadiendo...' : 'Add to Cart' }}
      </button>

    </div>

    

  </div>
</template>

<script setup>
import { ref } from 'vue';
import { cart, totalItems, totalPrice } from '@/stores/cart';
import { useRoute, useRouter } from 'vue-router';
import { onMounted } from 'vue';
import { defineProps } from 'vue';

const props = defineProps({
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
    type: String,
    default: '0'
  },
});

const quantity = ref(1);
const isAddingToCart = ref(false);

const increaseQuantity = () => {
  quantity.value++;
};

const decreaseQuantity = () => {
  if (quantity.value > 1) {
    quantity.value--;
  }
};

const addToCartHandler = async () => {
  try {
    isAddingToCart.value = true;

    const result = await addToCart([
      {
        id: props.id,
        quantity: quantity.value
      }
    ]);

    if (result.success) {
      alert(`Producto añadido al carrito! Total: $${result.totalAmount}`);
    } else {
      alert(`Error: ${result.error || 'No se pudo añadir al carrito'}`);
    }
  } catch (error) {
    console.error('Error:', error);
    alert('Ocurrió un error inesperado');
  } finally {
    isAddingToCart.value = false;
  }
};

const addToCart = () => {
  const product = {
    id: props.id,
    url: props.image,
    name: props.name,
    description: props.description,
    price: parseFloat(props.price || '0'),
    quantity: 1,
  };

  const existingProduct = cart.value.find(item => item.id === product.id);
  if (existingProduct) {
    existingProduct.quantity += 1;
  } else {
    cart.value.push(product);
  }

  totalItems.value += 1;
  totalPrice.value += product.price;

  localStorage.setItem('cart', JSON.stringify(cart.value));
  localStorage.setItem('totalItems', totalItems.value);
  localStorage.setItem('totalPrice', totalPrice.value);
};

onMounted(() => {
  console.log('Card props:', props);
});
</script>