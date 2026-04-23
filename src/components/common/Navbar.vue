<template>
  <header class="w-full sticky top-0 left-0 z-50 bg-white dark:bg-[#121212] border-b border-black/10 dark:border-white/10">
    <nav class="max-w-6xl mx-auto flex items-center justify-between px-6 md:px-10 h-16">

      <a href="/" class="flex items-center gap-2 font-serif text-xl font-semibold tracking-tight text-gray-900 dark:text-white">
        <span class="w-2 h-2 rounded-full bg-[#D85A30] mb-0.5 inline-block"></span>
        PizzaDelBarrio
      </a>

      <ul class="hidden sm:flex items-center gap-8">
        <li>
          <a href="/menu"
            class="text-sm font-medium text-gray-500 dark:text-gray-400 hover:text-gray-900 dark:hover:text-white border-b-2 border-transparent hover:border-[#D85A30] pb-0.5 transition-all duration-200">
            Menú
          </a>
        </li>
        <li>
          <a href="/about"
            class="text-sm font-medium text-gray-500 dark:text-gray-400 hover:text-gray-900 dark:hover:text-white border-b-2 border-transparent hover:border-[#D85A30] pb-0.5 transition-all duration-200">
            Sobre nosotros
          </a>
        </li>
      </ul>

      <div class="flex items-center gap-3">
        <a href="/cart"
          class="flex items-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] text-white text-sm font-medium px-4 py-2 rounded-full transition-all duration-200 hover:scale-[1.03]">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
            <path d="M6 2L3 6v14a2 2 0 002 2h14a2 2 0 002-2V6l-3-4z"/>
            <line x1="3" y1="6" x2="21" y2="6"/>
            <path d="M16 10a4 4 0 01-8 0"/>
          </svg>
          <span class="hidden sm:inline">Carrito</span>
          <span class="bg-white/25 text-xs font-medium px-2 py-0.5 rounded-full">{{ totalItems }}</span>
        </a>

        <button
          @click="toggleMenu"
          class="sm:hidden flex items-center justify-center w-9 h-9 border border-black/20 dark:border-white/20 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-white/10 transition-colors"
          aria-label="Abrir menú"
        >
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" viewBox="0 0 24 24">
            <line x1="3" y1="6" x2="21" y2="6"/>
            <line x1="3" y1="12" x2="21" y2="12"/>
            <line x1="3" y1="18" x2="21" y2="18"/>
          </svg>
        </button>
      </div>
    </nav>

    <div
      v-show="menuOpen"
      class="sm:hidden border-t border-black/10 dark:border-white/10 px-6 pb-4 bg-white dark:bg-[#121212]"
    >
      <a href="/menu"
        class="block text-sm font-medium text-gray-600 dark:text-gray-400 hover:text-[#D85A30] dark:hover:text-[#D85A30] py-3 border-b border-black/5 dark:border-white/5 transition-colors">
        Menú
      </a>
      <a href="/about"
        class="block text-sm font-medium text-gray-600 dark:text-gray-400 hover:text-[#D85A30] dark:hover:text-[#D85A30] py-3 transition-colors">
        Sobre nosotros
      </a>
    </div>
  </header>
</template>

<script>
import { totalItems } from '@/stores/cart';

export default {
  name: 'Navbar',
  data() {
    return { 
      menuOpen: false 
    };
  },
  computed: {
    totalItems() {
      // Asegúrate de que totalItems sea una referencia reactiva o un valor directo
      return totalItems.value !== undefined ? totalItems.value : totalItems;
    }
  },
  methods: {
    toggleMenu() {
      this.menuOpen = !this.menuOpen;
    }
  }
};
</script>