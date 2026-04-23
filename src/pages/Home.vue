<script setup>
import Hero from '@/components/sections/Hero.vue';
import Categories from '@/components/sections/Categories.vue';
import '@fontsource-variable/inconsolata';
</script>

<template>
  <div>
    <Hero />
    <div class="antialiased w-full sm:max-w-[95%] py-1 sm:py-4 px-9 mx-auto">
      <Categories/>
    </div>  
  </div>
</template>