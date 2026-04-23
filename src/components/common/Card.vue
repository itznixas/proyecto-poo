<template>
  <div class="p-4 border rounded-lg flex flex-col gap-4">
    <div class="bg-gray-200 rounded-lg">
      <img :src="image" :alt="name" id="img-producto" class="w-full h-auto">
    </div>
    <span id="nombre-producto">{{ name || 'Sin nombre' }}</span>
    <span id="descripcion">{{ description || 'Sin descripción' }}</span>
    <span id="price">${{ price || '0' }}</span>
    <router-link
      :to="{ name: 'ViewProduct', params: { id: id } }"
      class="text-blue-500 underline"
    >
      Ver detalles
    </router-link>
    
    <div class="quantity">
      <button @click="decreaseQuantity">-</button>
      <span>{{ quantity }}</span>
      <button @click="increaseQuantity">+</button>
    </div>

    <button @click="addToCartHandler" :disabled="isAddingToCart">
      {{ isAddingToCart ? 'Añadiendo...' : 'Añadir al carrito' }}
    </button>

    <button @click="addToCart" class="bg-black text-white px-4 py-2 rounded-full">
      Añadir al carrito
    </button>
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