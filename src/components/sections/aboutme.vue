<template>
  <div class="font-sans">

    <!-- HERO -->
    <section class="relative h-[70vh] min-h-[480px] overflow-hidden">
      <img
        src="https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=1400&q=80"
        class="absolute inset-0 w-full h-full object-cover object-center"
        alt="Pizza artesanal"
      />
      <div class="absolute inset-0 bg-black/60"></div>
      <div class="absolute inset-0 flex flex-col items-center justify-center text-center px-6 gap-4">
        <span class="bg-[#D85A30] text-white text-xs font-semibold uppercase tracking-widest px-4 py-1.5 rounded-full">
          Desde 2018
        </span>
        <h1 class="font-serif text-5xl sm:text-6xl lg:text-7xl font-semibold text-white max-w-3xl leading-tight">
          Nuestra Historia
        </h1>
        <p class="text-gray-300 text-base sm:text-lg max-w-md leading-relaxed">
          Una oda a la tradición, la paciencia y el sabor auténtico que define a nuestro barrio.
        </p>
      </div>
    </section>

    <!-- HISTORIA -->
    <section class="max-w-6xl mx-auto px-6 md:px-10 py-20 grid grid-cols-1 lg:grid-cols-2 gap-12 lg:gap-16 items-center">
      <div class="flex flex-col gap-6">
        <p class="text-xs font-semibold uppercase tracking-widest text-[#D85A30]">El Corazón del Barrio</p>
        <p class="text-gray-700 dark:text-gray-300 text-base leading-relaxed">
          PizzaDelBarrio no nació en un laboratorio de marketing, sino en la cocina de
          una casa donde el aroma a orégano y levadura fresca era el lenguaje del afecto.
          Somos vecinos alimentando a vecinos.
        </p>
        <p class="text-gray-700 dark:text-gray-300 text-base leading-relaxed">
          Cada local que abrimos es una extensión de nuestra sala de estar. Creemos en
          el comercio de cercanía, en saludar por el nombre y en que la mejor pizza es
          la que se comparte con la gente que hace que este barrio sea único.
        </p>
        <div class="w-12 h-px bg-[#D85A30] my-2"></div>
        <div class="flex gap-12">
          <div>
            <p class="text-4xl font-serif font-semibold text-gray-900 dark:text-white">12</p>
            <p class="text-xs uppercase tracking-widest text-gray-400 mt-1">Productores locales</p>
          </div>
          <div>
            <p class="text-4xl font-serif font-semibold text-gray-900 dark:text-white">06</p>
            <p class="text-xs uppercase tracking-widest text-gray-400 mt-1">Barrios conectados</p>
          </div>
        </div>
      </div>

      <div class="relative">
        <img
          src="https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=800&q=80"
          class="w-full h-[320px] sm:h-[400px] object-cover rounded-2xl"
          alt="Familia pizzería"
        />
        <div class="absolute -bottom-4 -left-4 w-24 h-24 rounded-2xl bg-[#D85A30]/10 -z-10"></div>
        <div class="absolute -top-4 -right-4 w-16 h-16 rounded-full border-2 border-[#D85A30]/30 -z-10"></div>
      </div>
    </section>

    <!-- PROCESO ARTESANAL -->
    <section class="bg-gray-50 dark:bg-gray-900 py-20">
      <div class="max-w-6xl mx-auto px-6 md:px-10">
        <div class="text-center mb-14">
          <p class="text-xs font-semibold uppercase tracking-widest text-[#D85A30] mb-3">Proceso Artesanal</p>
          <h2 class="font-serif text-3xl sm:text-4xl font-semibold text-gray-900 dark:text-white max-w-lg mx-auto leading-snug">
            Honramos el tiempo. Sin atajos, sin prisas.
          </h2>
          <p class="text-gray-500 dark:text-gray-400 text-sm mt-3 max-w-sm mx-auto">
            Solo la alquimia de los elementos básicos.
          </p>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-3 gap-6">
          <div class="bg-white dark:bg-gray-800 rounded-2xl p-8 border border-black/5 dark:border-white/5">
            <div class="w-10 h-10 rounded-full bg-[#D85A30]/10 flex items-center justify-center mb-6">
              <svg class="w-5 h-5 text-[#D85A30]" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
                <path d="M12 6v6h4.5m4.5 0a9 9 0 11-18 0 9 9 0 0118 0z"/>
              </svg>
            </div>
            <h3 class="font-serif text-xl font-semibold text-gray-900 dark:text-white mb-3">48 Horas</h3>
            <p class="text-sm text-gray-500 dark:text-gray-400 leading-relaxed">
              Nuestra masa reposa durante dos días enteros. Este proceso de fermentación lenta
              garantiza una digestión ligera y un sabor profundo y complejo.
            </p>
          </div>

          <div class="bg-[#D85A30] rounded-2xl p-8">
            <div class="w-10 h-10 rounded-full bg-white/20 flex items-center justify-center mb-6">
              <svg class="w-5 h-5 text-white" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
                <path d="M12 3v2.25m6.364.386l-1.591 1.591M21 12h-2.25m-.386 6.364l-1.591-1.591M12 18.75V21m-4.773-4.227l-1.591 1.591M5.25 12H3m4.227-4.773L5.636 5.636M15.75 12a3.75 3.75 0 11-7.5 0 3.75 3.75 0 017.5 0z"/>
              </svg>
            </div>
            <h3 class="font-serif text-xl font-semibold text-white mb-3">Orgánico & Local</h3>
            <p class="text-sm text-white/80 leading-relaxed">
              Seleccionamos tomates de huertas familiares y harinas de molinos locales.
              Si no es fresco y orgánico, no entra en nuestra cocina.
            </p>
          </div>

          <div class="bg-white dark:bg-gray-800 rounded-2xl p-8 border border-black/5 dark:border-white/5">
            <div class="w-10 h-10 rounded-full bg-[#D85A30]/10 flex items-center justify-center mb-6">
              <svg class="w-5 h-5 text-[#D85A30]" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
                <path d="M15.362 5.214A8.252 8.252 0 0112 21 8.25 8.25 0 016.038 7.048 8.287 8.287 0 009 9.6a8.983 8.983 0 013.361-6.867 8.21 8.21 0 003 2.48z"/>
                <path d="M12 18a3.75 3.75 0 00.495-7.467 5.99 5.99 0 00-1.925 3.546 5.974 5.974 0 01-2.133-1A3.75 3.75 0 0012 18z"/>
              </svg>
            </div>
            <h3 class="font-serif text-xl font-semibold text-gray-900 dark:text-white mb-3">Fuego de Leña</h3>
            <p class="text-sm text-gray-500 dark:text-gray-400 leading-relaxed">
              El horno de barro es el alma del local. La temperatura extrema sella el sabor
              y crea esa textura crujiente y alveolada inconfundible.
            </p>
          </div>
        </div>
      </div>
    </section>

  <!-- GALERÍA — responsive corregida -->
<section class="max-w-6xl mx-auto px-6 md:px-10 py-20">

  <!-- Mobile: columna única -->
  <div class="flex flex-col gap-4 sm:hidden">
    <div class="overflow-hidden rounded-2xl h-56">
      <img src="/imgs/pizza.avif" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700" alt="Pizza" />
    </div>
    <div class="overflow-hidden rounded-2xl h-48">
      <img src="/imgs/bebidas.png" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700" alt="Bebidas" />
    </div>
    <div class="overflow-hidden rounded-2xl h-48">
      <img src="/imgs/empanadas.png" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700" alt="Empanadas" />
    </div>
  </div>

  <!-- Desktop: layout asimétrico con alturas en las celdas, no en el grid -->
  <div class="hidden sm:grid grid-cols-2 gap-4">
    <!-- Imagen grande izquierda -->
    <div class="overflow-hidden rounded-2xl h-[480px]">
      <img src="/imgs/pizza.avif" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700" alt="Pizza" />
    </div>
    <!-- Dos imágenes derecha -->
    <div class="flex flex-col gap-4">
      <div class="overflow-hidden rounded-2xl h-[232px]">
        <img src="/imgs/bebidas.png" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700" alt="Bebidas" />
      </div>
      <div class="overflow-hidden rounded-2xl h-[232px]">
        <img src="/imgs/empanadas.png" class="w-full h-full object-cover hover:scale-105 transition-transform duration-700" alt="Empanadas" />
      </div>
    </div>
  </div>

</section>

    <!-- CTA FINAL -->
    <section class="mx-4 sm:mx-6 md:mx-10 mb-16 rounded-3xl bg-gray-900 dark:bg-black py-20 px-6 flex flex-col items-center justify-center text-center gap-6">
      <p class="text-gray-400 text-sm uppercase tracking-widest">¿Listo para probarnos?</p>
      <h2 class="font-serif text-3xl sm:text-4xl font-semibold text-white">
        Ven a probar el barrio.
      </h2>
      <router-link
        to="/menu"
        class="inline-flex items-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] text-white text-sm font-medium px-8 py-3 rounded-full transition-all duration-200 hover:scale-[1.03]">
        Ver el Menú
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
      </router-link>
    </section>

  </div>
</template>

<script>
export default {
  name: 'About'
}
</script>