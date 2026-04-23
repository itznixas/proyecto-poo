<template>
  <div class="max-w-7xl mx-auto px-6 md:px-10">


    <!-- Filtros: solo cuando hay productos -->
    <div v-if="hasProducts" class="flex flex-row flex-wrap gap-3 pb-10">
      <button
        v-for="category in categories"
        :key="category.id"
        @click="filterProducts(category.id)"
        class="px-5 py-2 border border-black/20 dark:border-white/20 rounded-full text-sm font-medium transition-all duration-200"
        :class="selectedCategory === category.id
          ? 'bg-[#D85A30] border-[#D85A30] text-white'
          : 'text-gray-600 dark:text-gray-400 hover:border-[#D85A30] hover:text-[#D85A30]'"
      >
        {{ category.name }}
      </button>
    </div>

    <!-- 🔄 Estado 1: Cargando -->
    <div v-if="loading" class="flex flex-col items-center justify-center py-32 gap-6">
      <div class="relative">
        <div class="w-28 h-28 rounded-full bg-gray-100 dark:bg-gray-800 flex items-center justify-center">
          <svg class="w-10 h-10 text-[#D85A30] animate-spin" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" d="M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0l3.181 3.183a8.25 8.25 0 0013.803-3.7M4.031 9.865a8.25 8.25 0 0113.803-3.7l3.181 3.182m0-4.991v4.99"/>
          </svg>
        </div>
        <div class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-10 h-0.5 bg-[#D85A30]/40 rounded-full"></div>
      </div>

      <div class="flex flex-col items-center gap-2 mt-2">
        <h2 class="text-2xl font-semibold text-gray-800 dark:text-white text-center">
          Nuestra cocina se está<br>preparando
        </h2>
        <p class="text-sm text-gray-500 dark:text-gray-400 text-center max-w-xs leading-relaxed">
          Estamos horneando algo especial. Nuestro menú<br>
          artesanal no está disponible en este momento,<br>
          pero volveremos muy pronto.
        </p>
      </div>

      <div class="flex items-center gap-3 mt-1">
        <router-link to="/"
          class="bg-[#D85A30] hover:bg-[#993C1D] text-white text-sm font-medium px-6 py-2.5 rounded-full transition-all duration-200">
          Volver al Inicio
        </router-link>
        <router-link to="/contact"
          class="border border-black/20 dark:border-white/20 text-gray-700 dark:text-gray-300 hover:border-[#D85A30] hover:text-[#D85A30] text-sm font-medium px-6 py-2.5 rounded-full transition-all duration-200">
          Contactar
        </router-link>
      </div>

      <div class="flex items-center gap-4 mt-4 opacity-30">
        <svg class="w-5 h-5 text-gray-400" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14H9V8h2v8zm4 0h-2V8h2v8z"/></svg>
        <svg class="w-5 h-5 text-gray-400" fill="currentColor" viewBox="0 0 24 24"><path d="M18.06 22.99h1.66c.84 0 1.53-.64 1.63-1.46L23 5.05h-5V1h-1.97v4.05h-4.97l.3 2.34c1.71.47 3.31 1.32 4.27 2.26 1.44 1.42 2.43 2.89 2.43 5.29v8.05zM1 21.99V21h15.03v.99c0 .55-.45 1-1.01 1H2.01c-.56 0-1.01-.45-1.01-1zm15.03-7c0-4.5-6.35-5-7.52-5C7.2 9.99 1 10.5 1 14.99v1h15.03v-1z"/></svg>
        <svg class="w-5 h-5 text-gray-400" fill="currentColor" viewBox="0 0 24 24"><path d="M18.06 22.99h1.66c.84 0 1.53-.64 1.63-1.46L23 5.05h-5V1h-1.97v4.05h-4.97l.3 2.34c1.71.47 3.31 1.32 4.27 2.26 1.44 1.42 2.43 2.89 2.43 5.29v8.05zM1 21.99V21h15.03v.99c0 .55-.45 1-1.01 1H2.01c-.56 0-1.01-.45-1.01-1zm15.03-7c0-4.5-6.35-5-7.52-5C7.2 9.99 1 10.5 1 14.99v1h15.03v-1z"/></svg>
      </div>
    </div>

    <!-- 📭 Estado 2: Sin productos (API respondió pero vacío) -->
    <div v-else-if="!hasProducts" class="flex flex-col items-center justify-center py-32 gap-6">
      <div class="relative">
        <div class="w-28 h-28 rounded-full bg-gray-100 dark:bg-gray-800 flex items-center justify-center">
          <svg class="w-10 h-10 text-[#D85A30]" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
            <path d="M9.813 15.904L9 18.75l-.813-2.846a4.5 4.5 0 00-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 003.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 003.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 00-3.09 3.09z"/>
            <path d="M18.259 8.715L18 9.75l-.259-1.035a3.375 3.375 0 00-2.455-2.456L14.25 6l1.036-.259a3.375 3.375 0 002.455-2.456L18 2.25l.259 1.035a3.375 3.375 0 002.456 2.456L21.75 6l-1.035.259a3.375 3.375 0 00-2.456 2.456z"/>
          </svg>
        </div>
        <div class="absolute -bottom-2 left-1/2 -translate-x-1/2 w-10 h-0.5 bg-[#D85A30]/40 rounded-full"></div>
      </div>

      <div class="flex flex-col items-center gap-2 mt-2">
        <h2 class="text-2xl font-semibold text-gray-800 dark:text-white text-center">
          Nada por aquí... por ahora
        </h2>
        <p class="text-sm text-gray-500 dark:text-gray-400 text-center max-w-xs leading-relaxed">
          Nuestro equipo está trabajando para traerte<br>
          nuevos productos. ¡Vuelve pronto!
        </p>
      </div>

      <router-link to="/"
        class="mt-1 inline-flex items-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] text-white text-sm font-medium px-6 py-2.5 rounded-full transition-all duration-200">
        Volver al Inicio
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
          <path d="M5 12h14M12 5l7 7-7 7"/>
        </svg>
      </router-link>
    </div>

    <!-- ✅ Estado 3: Grid de productos -->
    <div v-else class="grid grid-cols-1 sm:grid-cols-2 gap-7 md:grid-cols-3 lg:grid-cols-4 w-full pb-10">
      <Card
        v-for="product in filteredProducts"
        :key="product.id"
        :id="Number(product.id || 0)"
        :image="product.url"
        :name="product.name"
        :description="product.description"
        :price="String(product.price || 0)"
      />
    </div>

  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import Card from '../common/Card.vue';
import axios from 'axios';

const products = ref([]);
const categories = ref([{ id: 0, name: 'Todas' }]);
const loading = ref(true);
const selectedCategory = ref(0);

// ✅ Nueva computed
const hasProducts = computed(() => products.value.length > 0);

const filteredProducts = computed(() => {
  if (selectedCategory.value === 0) return products.value;
  return products.value.filter(p => p.category_id === selectedCategory.value);
});

const filterProducts = (categoryId) => {
  selectedCategory.value = categoryId;
};

const fetchProducts = async () => {
  try {
    loading.value = true;
    const response = await axios.get('http://localhost:5000/product/products');
    
    // ✅ El backend devuelve el array directamente
    const data = Array.isArray(response.data) 
      ? response.data 
      : response.data?.data ?? [];

    products.value = data.map(product => ({
      id: Number(product.id) || 0,
      name: product.name || '',
      description: product.description || '',
      price: product.price || '0',
      url: product.url || '',
      category_id: Number(product.category_id) || 0
    }));

    console.log('✅ Productos cargados:', products.value);
  } catch (error) {
    console.error('❌ Error:', error);
    products.value = [];
  } finally {
    loading.value = false;
  }
};

const fetchCategories = async () => {
  try {
    const response = await axios.get('http://localhost:5000/category/categories');

  
    const data = Array.isArray(response.data)
      ? response.data
      : response.data?.data ?? [];

    categories.value = [
      { id: 0, name: 'Todas' },
      ...data.map(c => ({ ...c, id: Number(c.id) }))
    ];

    console.log('✅ Categorías cargadas:', categories.value);
  } catch (error) {
    console.error('❌ Error categorías:', error);
  }
};

onMounted(async () => {
  await fetchProducts();
  await fetchCategories();
});
</script>