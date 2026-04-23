<template>
  <div id="gallery" class="relative w-full" data-carousel="slide">

    <div class="relative h-[calc(100vh-64px)] min-h-[500px] overflow-hidden w-full">

      <!-- Slides -->
      <div class="hidden duration-700 ease-in-out z-[5]" data-carousel-item>
        <img src="/imgs/pizza_fondo3.jpeg"
          class="absolute block w-full object-cover h-full -translate-x-1/2 -translate-y-1/2 top-1/2 left-1/2" alt="Pizza fondo2">
      </div>
      <div class="hidden duration-700 ease-in-out z-[5]" data-carousel-item="active">
        <img src="/imgs/pizzeria-gozo-16.jpeg"
          class="absolute block w-full object-cover h-full -translate-x-1/2 -translate-y-1/2 top-1/2 left-1/2" alt="Ingredientes frescos">
      </div>
      <div class="hidden duration-700 ease-in-out z-[5]" data-carousel-item>
        <img src="/imgs/pizza_fondo2.jpeg"
          class="absolute block w-full object-cover h-full -translate-x-1/2 -translate-y-1/2 top-1/2 left-1/2" alt="Fondo frescos">
      </div>

      <!-- Overlay con gradiente direccional -->
      <div class="absolute inset-0 z-10"
        style="background: linear-gradient(to right, rgba(0,0,0,0.85) 0%, rgba(0,0,0,0.5) 50%, rgba(0,0,0,0.1) 100%);">
      </div>
      <!-- Gradiente inferior sutil -->
      <div class="absolute inset-x-0 bottom-0 h-32 z-10"
        style="background: linear-gradient(to top, rgba(0,0,0,0.6), transparent);">
      </div>

      <!-- Contenido -->
      <div class="absolute inset-0 z-20 flex flex-col justify-center px-6 sm:px-12 lg:px-24">
        <div class="max-w-2xl flex flex-col gap-5 sm:gap-7">

          <!-- Badge -->
          <div class="flex items-center gap-2 w-max">
            <span class="w-2 h-2 rounded-full bg-[#D85A30] animate-pulse"></span>
            <span class="text-white/80 text-xs sm:text-sm font-medium uppercase tracking-[0.2em]">
              Nuevo Menú disponible
            </span>
          </div>

          <!-- Título -->
          <h1 class="font-serif text-5xl sm:text-6xl lg:text-7xl font-semibold text-white leading-[1.05]">
            Sabores que<br>
            enamoran en<br>
            <em class="not-italic text-[#D85A30]">Don Remolo.</em>
          </h1>

          <!-- Línea decorativa -->
          <div class="w-12 h-px bg-[#D85A30]"></div>

          <!-- Subtítulo -->
          <p class="text-base sm:text-lg text-white/70 leading-relaxed max-w-md">
            Pizzas, bebidas, empanadas y postres,<br class="hidden sm:block">
            todo preparado con pasión en un solo lugar.
          </p>

          <!-- Botones -->
          <div class="flex flex-wrap gap-3 mt-1">
            <a href="/Menu"
              class="inline-flex items-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] text-white font-medium text-sm sm:text-base px-7 py-3 rounded-full transition-all duration-200 hover:scale-[1.03] shadow-lg">
              Ver Catálogo
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
            </a>
            <button type="button"
              class="inline-flex items-center gap-2 bg-white/10 hover:bg-white/20 backdrop-blur-sm text-white font-medium text-sm sm:text-base px-7 py-3 rounded-full border border-white/30 transition-all duration-200 hover:scale-[1.03]">
              Contacto
            </button>
          </div>

          <!-- Stats pequeños -->
          <div class="flex gap-8 mt-2 pt-6 border-t border-white/10">
            <div>
              <p class="text-2xl font-serif font-semibold text-white">12+</p>
              <p class="text-xs text-white/50 uppercase tracking-widest mt-0.5">Productores locales</p>
            </div>
            <div>
              <p class="text-2xl font-serif font-semibold text-white">06</p>
              <p class="text-xs text-white/50 uppercase tracking-widest mt-0.5">Barrios conectados</p>
            </div>
            <div>
              <p class="text-2xl font-serif font-semibold text-white">∞</p>
              <p class="text-xs text-white/50 uppercase tracking-widest mt-0.5">Sabor artesanal</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Indicador scroll -->
      <div class="absolute bottom-8 left-1/2 -translate-x-1/2 z-30 flex flex-col items-center gap-2 opacity-60">
        <span class="text-white text-xs uppercase tracking-widest">Scroll</span>
        <div class="w-px h-8 bg-white/50 animate-pulse"></div>
      </div>
    </div>

    <!-- Prev -->
    <button type="button"
      class="hidden sm:flex absolute top-0 start-0 z-30 items-center justify-center h-full px-4 cursor-pointer group focus:outline-none"
      data-carousel-prev>
      <span class="inline-flex items-center justify-center w-10 h-10 rounded-full bg-white/10 group-hover:bg-white/25 backdrop-blur-sm border border-white/20 transition-all duration-200">
        <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 19l-7-7 7-7"/></svg>
      </span>
    </button>

    <!-- Next -->
    <button type="button"
      class="hidden sm:flex absolute top-0 end-0 z-30 items-center justify-center h-full px-4 cursor-pointer group focus:outline-none"
      data-carousel-next>
      <span class="inline-flex items-center justify-center w-10 h-10 rounded-full bg-white/10 group-hover:bg-white/25 backdrop-blur-sm border border-white/20 transition-all duration-200">
        <svg class="w-4 h-4 text-white" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M9 5l7 7-7 7"/></svg>
      </span>
    </button>

  </div>
</template>