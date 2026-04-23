<template>
    <div class="slider h-[500px] w-full mt-2 relative rounded-3xl overflow-hidden">
      
      
      <div class="absolute bottom-0 w-full h-[120px] bg-black z-10"></div>
  
      <div class="list relative h-full">
        <div v-for="(item, index) in items" 
             :key="index" 
             :class="['item absolute inset-0 transition-opacity duration-500', { 'opacity-100 z-20': index === itemActive, 'opacity-0 z-0': index !== itemActive }]" 
             v-show="index === itemActive"> 
          
          <img :src="item.image" class="h-full w-full object-cover object-center"/>
  
          <div class="content absolute left-[10%] top-[20%] w-[500px] max-w-[80%] z-30 text-white">
            <p class="uppercase tracking-[10px]">{{ item.category }}</p>
            <h2 class="text-[40px] font-bold">{{ item.title }}</h2>
            <p>{{ item.description }}</p>
          </div>
        </div>
      </div>
  
      <div class="arrows absolute top-[50%] right-[20px] z-30 flex gap-2 transform -translate-y-1/2">
        <button @click="prev" class="bg-gray-500/50 hover:bg-gray-300 text-white hover:text-black w-10 h-10 rounded-md text-xl">
          &lt;
        </button>
        <button @click="next" class="bg-gray-500/50 hover:bg-gray-300 text-white hover:text-black w-10 h-10 rounded-md text-xl">
          &gt;
        </button>
      </div>
  
      
      <div class="thumbnail absolute bottom-0 w-full h-[120px] z-30 flex gap-3 px-6 box-border justify-center items-center">
        <div v-for="(item, index) in items" 
             :key="index" 
             :class="['cursor-pointer w-[100px] h-[90px] rounded-md overflow-hidden transition-all duration-300', { 'brightness-100': index === itemActive, 'brightness-50': index !== itemActive }]"
             @click="setActive(index)">
          <img :src="item.image" class="w-full h-full object-cover"/>
        </div>
      </div>
  
    </div>
  </template>
  

<script>
export default {
  name: "Slider",
  data() {
    return {
      items: [
        {
          image: "imgs/home.avif",
          category: "design",
          title: "Slider 01",
          description: "Lorem ipsum dolor sit amet consectetur adipisicing elit. Labore, neque?",
        },
        {
          image: "imgs/pizza-background.jpg",
          category: "design",
          title: "Slider 02",
          description: "Lorem ipsum dolor sit amet consectetur adipisicing elit. Labore, neque?",
        },
        {
          image: "imgs/bebidas-section.jpg",
          category: "design",
          title: "Slider 03",
          description: "Lorem ipsum dolor sit amet consectetur adipisicing elit. Labore, neque?",
        },
        {
          image: "imgs/helados.jpg",
          category: "design",
          title: "Slider 04",
          description: "Lorem ipsum dolor sit amet consectetur adipisicing elit. Labore, neque?",
        },
        {
          image: "imgs/fastfood.jpg",
          category: "design",
          title: "Slider 05",
          description: "Lorem ipsum dolor sit amet consectetur adipisicing elit. Labore, neque?",
        },
      ],
      itemActive: 0,
      refreshInterval: null,
    };
  },
  methods: {
    next() {
      this.itemActive = (this.itemActive + 1) % this.items.length;
      this.resetAutoRun();
    },
    prev() {
      this.itemActive = (this.itemActive - 1 + this.items.length) % this.items.length;
      this.resetAutoRun();
    },
    setActive(index) {
      this.itemActive = index;
      this.resetAutoRun();
    },
    resetAutoRun() {
      clearInterval(this.refreshInterval);
      this.startAutoRun();
    },
    startAutoRun() {
      this.refreshInterval = setInterval(() => {
        this.next();
      }, 5000);
    },
  },
  mounted() {
    this.startAutoRun();
  },
  beforeDestroy() {
    clearInterval(this.refreshInterval);
  },
};
</script>

<style scoped>
.item {
  position: absolute;
  inset: 0;
  transition: opacity 0.5s ease-in-out;
}
.item:not(.opacity-100) {
  z-index: 0;
}
.thumbnail .item {
  cursor: pointer;
}
</style>