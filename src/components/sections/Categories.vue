<template>
  <div class="my-16 w-full">

    <!-- Header -->
    <div class="flex items-end justify-between mb-8">
      <div>
        <p class="text-xs font-semibold uppercase tracking-widest text-[#D85A30] mb-2">Explora</p>
        <h3 class="text-4xl font-serif font-semibold text-gray-900 dark:text-white leading-tight">
          Nuestras categorías
        </h3>
      </div>
      <a href="/menu"
        class="hidden sm:inline-flex items-center gap-2 text-sm font-medium text-gray-500 dark:text-gray-400 hover:text-[#D85A30] transition-colors">
        Ver todo el menú
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
      </a>
    </div>

    <!-- Grid principal: 2 columnas en desktop -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">

      <!-- Columna izquierda: Pizza grande -->
      <a href="/menu?cat=pizza"
        class="group relative h-[480px] lg:h-full min-h-[480px] overflow-hidden rounded-2xl bg-cover bg-center bg-[url(/imgs/pizza.avif)]">
        <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent transition-all duration-500 group-hover:from-black/60"></div>
        <div class="absolute inset-0 p-8 flex flex-col justify-end">
          <span class="text-xs font-semibold uppercase tracking-widest text-[#D85A30] mb-2">Especialidad</span>
          <h4 class="text-5xl font-serif font-semibold text-white mb-3">Pizza</h4>
          <p class="text-sm text-gray-300 mb-4 opacity-0 group-hover:opacity-100 translate-y-2 group-hover:translate-y-0 transition-all duration-300">
            Masa artesanal, ingredientes frescos y el sabor de siempre.
          </p>
          <span class="inline-flex items-center gap-2 text-white text-sm font-medium bg-[#D85A30] w-max px-4 py-2 rounded-full opacity-0 group-hover:opacity-100 translate-y-2 group-hover:translate-y-0 transition-all duration-300">
            Ver pizzas
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
          </span>
        </div>
      </a>

      <!-- Columna derecha: 3 tarjetas apiladas -->
      <div class="grid grid-rows-3 gap-4 min-h-[480px]">

        <!-- Bebidas -->
        <a href="/menu?cat=bebidas"
          class="group relative overflow-hidden rounded-2xl bg-cover bg-center bg-[url(/imgs/bebidas.png)]">
          <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent transition-all duration-500 group-hover:from-black/60"></div>
          <div class="absolute inset-0 p-6 flex flex-col justify-end">
            <h4 class="text-3xl font-serif font-semibold text-white mb-1">Bebidas</h4>
            <span class="inline-flex items-center gap-1 text-white/70 text-xs font-medium opacity-0 group-hover:opacity-100 translate-y-1 group-hover:translate-y-0 transition-all duration-300">
              Ver bebidas
              <svg class="w-3 h-3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
            </span>
          </div>
        </a>

        <!-- Helados -->
        <a href="/menu?cat=helados"
          class="group relative overflow-hidden rounded-2xl bg-cover bg-center bg-[url(/imgs/helados.png)]">
          <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent transition-all duration-500 group-hover:from-black/60"></div>
          <div class="absolute inset-0 p-6 flex flex-col justify-end">
            <h4 class="text-3xl font-serif font-semibold text-white mb-1">Helados</h4>
            <span class="inline-flex items-center gap-1 text-white/70 text-xs font-medium opacity-0 group-hover:opacity-100 translate-y-1 group-hover:translate-y-0 transition-all duration-300">
              Ver helados
              <svg class="w-3 h-3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
            </span>
          </div>
        </a>

        <!-- Empanadas -->
        <a href="/menu?cat=empanadas"
          class="group relative overflow-hidden rounded-2xl bg-cover bg-center bg-[url(/imgs/empanadas.png)]">
          <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent transition-all duration-500 group-hover:from-black/60"></div>
          <div class="absolute inset-0 p-6 flex flex-col justify-end">
            <h4 class="text-3xl font-serif font-semibold text-white mb-1">Empanadas</h4>
            <p class="text-sm text-gray-300 mb-2 opacity-0 group-hover:opacity-100 translate-y-2 group-hover:translate-y-0 transition-all duration-300">
              Crujientes por fuera, rellenas de sabor por dentro.
            </p>
            <span class="inline-flex items-center gap-2 text-white text-sm font-medium bg-white/20 backdrop-blur-sm w-max px-4 py-2 rounded-full opacity-0 group-hover:opacity-100 translate-y-2 group-hover:translate-y-0 transition-all duration-300">
              Ver empanadas
              <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
            </span>
          </div>
        </a>

      </div>
    </div>

    <!-- Ver todo mobile -->
    <div class="sm:hidden flex justify-center mt-6">
      <a href="/menu"
        class="inline-flex items-center gap-2 border border-black/20 dark:border-white/20 text-sm font-medium text-gray-700 dark:text-gray-300 hover:border-[#D85A30] hover:text-[#D85A30] px-6 py-2.5 rounded-full transition-all duration-200">
        Ver todo el menú
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
      </a>
    </div>

  </div>
</template>

<script>
export default {
  name: 'Categories'
}
</script>