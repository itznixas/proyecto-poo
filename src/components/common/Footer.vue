<template>
  <footer class="bg-gray-50 dark:bg-[#0d0d0d] border-t border-black/5 dark:border-white/5 mt-16">
    <div class="max-w-6xl mx-auto px-6 md:px-10 py-12">

      <div class="flex flex-col md:flex-row md:items-start md:justify-between gap-10">

        <div class="flex flex-col gap-3 max-w-xs">
          <a href="/" class="flex items-center gap-2 font-serif text-xl font-semibold text-gray-900 dark:text-white">
            <span class="w-2 h-2 rounded-full bg-[#D85A30] inline-block"></span>
            PizzaDelBarrio
          </a>
          <p class="text-sm text-gray-500 dark:text-gray-400 leading-relaxed">
            Pizzas, bebidas, empanadas y postres. Todo hecho con amor en Don Remolo.
          </p>
        </div>

        <div class="flex flex-wrap gap-12">
          <div class="flex flex-col gap-3">
            <p class="text-xs font-semibold uppercase tracking-widest text-gray-400 dark:text-gray-500">Navegar</p>
            <a href="/menu" class="text-sm text-gray-600 dark:text-gray-400 hover:text-[#D85A30] dark:hover:text-[#D85A30] transition-colors">Menú</a>
            <a href="/about" class="text-sm text-gray-600 dark:text-gray-400 hover:text-[#D85A30] dark:hover:text-[#D85A30] transition-colors">Sobre nosotros</a>
            <a href="/cart" class="text-sm text-gray-600 dark:text-gray-400 hover:text-[#D85A30] dark:hover:text-[#D85A30] transition-colors">Carrito</a>
          </div>
          <div class="flex flex-col gap-3">
            <p class="text-xs font-semibold uppercase tracking-widest text-gray-400 dark:text-gray-500">Contacto</p>
            <a href="tel:+573001234567" class="text-sm text-gray-600 dark:text-gray-400 hover:text-[#D85A30] transition-colors">+57 300 123 4567</a>
            <a href="mailto:hola@pizzadelbarrio.co" class="text-sm text-gray-600 dark:text-gray-400 hover:text-[#D85A30] transition-colors">hola@pizzadelbarrio.co</a>
            <span class="text-sm text-gray-600 dark:text-gray-400">Barranquilla, Colombia</span>
          </div>
        </div>
      </div>

      <div class="border-t border-black/5 dark:border-white/5 mt-10 pt-6 flex flex-col sm:flex-row items-center justify-between gap-3">
        <span class="text-xs text-gray-400 dark:text-gray-500">
          © {{ currentYear }} PizzaDelBarrio. Todos los derechos reservados.
        </span>
        
        <div class="flex items-center gap-4">
          <a href="#" aria-label="Instagram" class="text-gray-400 hover:text-[#D85A30] transition-colors">
            <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 1.366.062 2.633.336 3.608 1.311.975.975 1.249 2.242 1.311 3.608.058 1.266.07 1.646.07 4.85s-.012 3.584-.07 4.85c-.062 1.366-.336 2.633-1.311 3.608-.975.975-2.242 1.249-3.608 1.311-1.266.058-1.646.07-4.85.07s-3.584-.012-4.85-.07c-1.366-.062-2.633-.336-3.608-1.311-.975-.975-1.249-2.242-1.311-3.608C2.175 15.584 2.163 15.204 2.163 12s.012-3.584.07-4.85c.062-1.366.336-2.633 1.311-3.608.975-.975 2.242-1.249 3.608-1.311C8.416 2.175 8.796 2.163 12 2.163zm0-2.163C8.741 0 8.332.014 7.052.072 5.197.157 3.355.673 2.014 2.014.673 3.355.157 5.197.072 7.052.014 8.332 0 8.741 0 12c0 3.259.014 3.668.072 4.948.085 1.855.601 3.697 1.942 5.038 1.341 1.341 3.183 1.857 5.038 1.942C8.332 23.986 8.741 24 12 24s3.668-.014 4.948-.072c1.855-.085 3.697-.601 5.038-1.942 1.341-1.341 1.857-3.183 1.942-5.038.058-1.28.072-1.689.072-4.948s-.014-3.668-.072-4.948c-.085-1.855-.601-3.697-1.942-5.038C20.645.673 18.803.157 16.948.072 15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zm0 10.162a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>
          </a>
          <a href="#" aria-label="Facebook" class="text-gray-400 hover:text-[#D85A30] transition-colors">
            <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M24 12.073C24 5.405 18.627 0 12 0S0 5.405 0 12.073C0 18.1 4.388 23.094 10.125 24v-8.437H7.078v-3.49h3.047V9.41c0-3.025 1.792-4.697 4.533-4.697 1.312 0 2.686.235 2.686.235v2.97h-1.513c-1.491 0-1.956.93-1.956 1.884v2.25h3.328l-.532 3.49h-2.796V24C19.612 23.094 24 18.1 24 12.073z"/></svg>
          </a>
          <a href="#" aria-label="WhatsApp" class="text-gray-400 hover:text-[#D85A30] transition-colors">
            <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>
          </a>
        </div>
      </div>

    </div>
  </footer>
</template>

<script>
export default {
  name: 'Footer',
  computed: {
    currentYear() {
      return new Date().getFullYear();
    }
  }
};
</script>                           