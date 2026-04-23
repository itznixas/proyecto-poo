<template>
  <div class="antialiased max-w-[95%] md:max-w-[90%] lg:max-w-[85%] px-9 pt-28 mx-auto md:pt-32">
    <div v-if="product" class="flex flex-col lg:flex-row md:gap-5 w-full">
      <div class="flex-1 w-full">
        <img
          :src="product.url"
          :alt="product.name"
          class="w-full md:h-[600px] rounded-lg bg-gray-300 object-cover object-center"
        />
      </div>

      <div class="flex flex-col gap-2 pt-5 md:p-0 w-full flex-1">
        <p class="font-bold">
          <span class="font-semibold text-gray-600">Producto</span>
          <br />{{ product.name }}
        </p>
        <p class="font-bold">
          <span class="font-semibold text-gray-600">Descripción</span>
          <br />{{ product.description }}
        </p>
        <p class="font-bold">
          <span class="font-semibold text-gray-600">Precio</span>
          <br />${{ product.price }}
        </p>
        <button 
      @click="addToCart"
      class="p-3 bg-red-500 text-white rounded-lg"
    >
  Añadir al carrito
</button>
      </div>
    </div>

    <div v-else class="text-center text-red-500">
      <p>{{ errorMessage }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRoute } from 'vue-router';
import { cart, totalItems, totalPrice } from '@/stores/cart';
import axios from 'axios';

const route = useRoute();

const product = ref(null);
const errorMessage = ref('');
const loading = ref(false);

const fetchProduct = async () => {
  const id = route.params.id;
  console.log('id recibido', id)
  product.value = null;
  errorMessage.value = '';
  loading.value = true;

  try {
    const response = await axios.get(`http://localhost:5000/product/products/${id}`);
    product.value = response.data;
  } catch (error) {
    errorMessage.value = `No se pudo cargar el producto con ID ${id}.`;
    console.error(errorMessage.value, error);
  } finally {
    loading.value = false;
  }
};


const addToCart = () => {
  if (!product.value) return; 

  const productToAdd = {
    id: product.value.id,
    url: product.value.url,
    name: product.value.name,
    description: product.value.description,
    price: parseFloat(product.value.price),
    quantity: 1,
  };

  const existingProduct = cart.value.find(item => item.id === productToAdd.id);
  if (existingProduct) {
    existingProduct.quantity += 1;
  } else {
    cart.value.push(productToAdd);
  }

  totalItems.value += 1;
  totalPrice.value += productToAdd.price;

  localStorage.setItem('cart', JSON.stringify(cart.value));
  localStorage.setItem('totalItems', totalItems.value);
  localStorage.setItem('totalPrice', totalPrice.value);

  console.log('Producto agregado al carrito', productToAdd);
};

onMounted(() => {
  fetchProduct();
});

watch(() => route.params.id, fetchProduct);
</script>