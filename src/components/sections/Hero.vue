<template>
  <div id="gallery" class="relative w-full" data-carousel="slide">

    <div class="relative h-[calc(100vh-64px)] min-h-[500px] overflow-hidden rounded-lg w-full">
      
      <div class="hidden duration-700 ease-in-out z-[5]" data-carousel-item>
        <img src="/imgs/pizza_fondo3.jpeg"
            class="absolute block w-full object-cover h-full -translate-x-1/2 -translate-y-1/2 top-1/2 left-1/2"
             alt="Pizza fondo2">
      </div>
      <div class="hidden duration-700 ease-in-out z-[5]" data-carousel-item="active">
        <img src="/imgs/pizzeria-gozo-16.jpeg"
            class="absolute block w-full object-cover h-full -translate-x-1/2 -translate-y-1/2 top-1/2 left-1/2"
             alt="Ingredientes frescos">
      </div>
      <div class="hidden duration-700 ease-in-out z-[5]" data-carousel-item>
       <img src="/imgs/pizza_fondo2.jpeg"
            class="absolute block w-full object-cover h-full -translate-x-1/2 -translate-y-1/2 top-1/2 left-1/2"
             alt="Fondo frescos">
      </div>

      <div class="absolute inset-0 bg-black/50 z-10"></div>

      <div class="absolute inset-0 z-20 flex flex-col justify-center px-6 sm:px-12 lg:px-24 max-w-7xl mx-auto w-full gap-4 sm:gap-6">
        
        <span class="bg-white/20 backdrop-blur-md text-white text-xs sm:text-sm font-medium px-4 py-1.5 rounded-full border border-white/30 shadow-lg w-max uppercase tracking-wider">
          ¡Nuevo Menú disponible!
        </span>

        <h3 class="text-4xl sm:text-6xl lg:text-8xl font-bold text-white leading-[1.1] max-w-4xl">
          Sabores que enamoran en <span class="text-red-500">Don remolo.</span>
        </h3>

        <p class="text-lg sm:text-xl md:text-2xl font-light text-gray-200 max-w-2xl leading-relaxed">
          Pizzas, bebidas, empanadas y postres, todo preparado con pasión en un solo lugar.
        </p>

        <div class="flex flex-wrap gap-4 mt-2">
          <a href="/Menu" 
            class="text-white bg-red-600 hover:bg-red-700 focus:ring-4 focus:ring-red-300 font-semibold rounded-full text-sm md:text-base px-8 py-3 text-center transition-all transform hover:scale-105 shadow-lg">
            Ver Catálogo
          </a>
          <button type="button" 
            class="text-gray-900 bg-white border border-gray-300 hover:bg-gray-100 focus:ring-4 focus:ring-gray-100 font-semibold rounded-full text-sm md:text-base px-8 py-3 transition-all transform hover:scale-105 shadow-lg">
            Contacto
          </button>
        </div>
      </div>
    </div>

    <button type="button" class="hidden sm:flex absolute top-0 start-0 z-30 items-center justify-center h-full px-4 cursor-pointer group focus:outline-none" data-carousel-prev>
      <span class="inline-flex items-center justify-center w-12 h-12 rounded-full bg-white/10 group-hover:bg-white/30 backdrop-blur-sm transition-all">
        <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"/></svg>
      </span>
    </button>
    
    <button type="button" class="hidden sm:flex absolute top-0 end-0 z-30 items-center justify-center h-full px-4 cursor-pointer group focus:outline-none" data-carousel-next>
      <span class="inline-flex items-center justify-center w-12 h-12 rounded-full bg-white/10 group-hover:bg-white/30 backdrop-blur-sm transition-all">
        <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/></svg>
      </span>
    </button>
  </div>
</template>