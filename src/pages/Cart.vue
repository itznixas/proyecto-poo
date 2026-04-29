<template>
  <div class="max-w-6xl mx-auto px-6 md:px-10 pt-28 pb-16">

    <h1 class="font-serif text-3xl sm:text-4xl font-semibold text-gray-900 dark:text-white mb-10">
      Tu Canasta
    </h1>

    <!-- Carrito vacío -->
    <div v-if="cart.length === 0" class="flex flex-col items-center justify-center py-20 gap-4">
      <div class="relative mb-2">
        <svg class="w-24 h-24 text-gray-200 dark:text-gray-700" fill="currentColor" viewBox="0 0 24 24">
          <path d="M7 18c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm10 0c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm-1.45-5c.75 0 1.41-.41 1.75-1.03l3.58-6.49A1 1 0 0020 4H5.21L4.27 2H1v2h2l3.6 7.59-1.35 2.44C4.52 15.37 5.48 17 7 17h12v-2H7.42l1.1-2h7.03z"/>
        </svg>
        <span class="absolute bottom-1 right-1 text-lg">🍕</span>
      </div>
      <h2 class="text-2xl font-semibold text-gray-800 dark:text-white">Tu carrito está vacío</h2>
      <p class="text-sm text-gray-500 dark:text-gray-400 text-center max-w-xs leading-relaxed">
        Parece que aún no has añadido nada al carrito.<br>
        ¡Nuestras pizzas artesanales te están esperando!
      </p>
      <router-link to="/menu"
        class="mt-2 inline-flex items-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] text-white text-sm font-medium px-6 py-3 rounded-full transition-all duration-200 hover:scale-[1.03]">
        Explorar el Menú
        <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
      </router-link>
    </div>

    <!-- Carrito con productos -->
    <div v-else class="flex flex-col lg:flex-row gap-8 items-start">

      <!-- Lista de productos -->
      <div class="flex-1 flex flex-col gap-3">
        <ProductCart
          v-for="product in cart"
          :key="product.id"
          :id="product.id || 0"
          :image="product.url || ''"
          :name="product.name || ''"
          :description="product.description || ''"
          :price="parseFloat(product.price) || 0"
          :quantity="product.quantity || 0"
        />
      </div>

      <!-- Order Summary -->
      <div class="w-full lg:w-80 bg-white dark:bg-gray-900 border border-black/10 dark:border-white/10 rounded-2xl p-6 flex flex-col gap-4 sticky top-24">

        <h2 class="font-serif text-lg font-semibold text-gray-900 dark:text-white">
          Resumen del Pedido
        </h2>

        <!-- Líneas -->
        <div class="flex flex-col gap-3 text-sm">
          <div class="flex justify-between text-gray-600 dark:text-gray-400">
            <span>Subtotal</span>
            <span>${{ totalPrice.toFixed(2) }}</span>
          </div>
          <div class="flex justify-between text-gray-600 dark:text-gray-400">
            <span>Envío</span>
            <span>$3.50</span>
          </div>
          <div class="flex justify-between text-gray-600 dark:text-gray-400">
            <span>Impuesto estimado</span>
            <span>${{ (totalPrice * 0.08).toFixed(2) }}</span>
          </div>
        </div>

        <!-- Divisor -->
        <div class="border-t border-black/10 dark:border-white/10 pt-3 flex justify-between items-center">
          <span class="font-semibold text-gray-900 dark:text-white">Total</span>
          <span class="text-2xl font-serif font-semibold text-[#D85A30]">
            ${{ (totalPrice + 3.50 + totalPrice * 0.08).toFixed(2) }}
          </span>
        </div>

        <!-- Botón checkout -->
        <button
          @click="checkout"
          class="w-full flex items-center justify-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] text-white font-medium text-sm py-3.5 rounded-full transition-all duration-200 hover:scale-[1.02] mt-1">
          Proceder al Pago
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><path d="M5 12h14M12 5l7 7-7 7"/></svg>
        </button>

        <!-- Secure checkout -->
        <div class="flex items-center justify-center gap-2 text-xs text-gray-400">
          <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
            <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
            <path d="M7 11V7a5 5 0 0110 0v4"/>
          </svg>
          Pago seguro
        </div>

        <!-- Botón eliminar carrito -->
        <button
          @click="deleteCartHandler"
          class="text-xs text-gray-400 hover:text-red-500 transition-colors text-center mt-1">
          Vaciar carrito
        </button>

      </div>
    </div>
  </div>
</template>
<script setup>
import { ref, onMounted } from 'vue';
import createCart, { getCart, updateCart, deleteCart, addToCart } from '@/utils/session';
import ProductCart from '../components/common/ProductCart.vue';
import { cart, totalItems, totalPrice, clearCart } from '@/stores/cart';
import { useRouter } from 'vue-router';

const router = useRouter();
const isLoading = ref(true);

const checkout = () => {
  router.push('/checkout');
};

onMounted(async () => {
  try {
    isLoading.value = true;

    const result = await createCart();

    const cartId = localStorage.getItem('cartSessionId');

    const cartData = await getCart(cartId);
    if (cartData.success) {
      cart.value = cartData.cart.cart_items.map(item => ({
        id: item.product_id,
        quantity: item.quantity,
        price: item.unit_price,
        subtotal: item.subtotal,
      }));

      totalPrice.value = cartData.cart.cart_items.reduce((sum, item) => sum + item.subtotal, 0);
    } else {
      console.error('Error al obtener carrito:', cartData.error);
    }
  } catch (error) {
    console.error('Error general:', error);
  } finally {
    isLoading.value = false;
  }
});

const addProductToCart = async (product) => {
  try {

    const result = await addToCart([
      {
        id: product.id,
        quantity: product.quantity || 1
      }
    ]);
    
    if (result.success) {
      console.log(`Producto añadido al carrito. Total: $${result.totalAmount}`);
    } else {
      console.error('Error al añadir producto:', result.error);
    }
    
  } catch (error) {
    console.error('Error inesperado:', error);
  }
};

const replaceCart = async () => {
  const cartId = localStorage.getItem('cartSessionId');
  const result = await updateCart(cartId, cart.value);
  if (!result.success) {
    console.error('Error al actualizar carrito:', result.error);
  }
};


const deleteCartHandler = async () => {
  const cartId = localStorage.getItem('cartSessionId');
  const confirmed = confirm('¿Seguro que quieres eliminar el carrito?');
  if (!confirmed) return;

  const result = await deleteCart(cartId);
  if (result.success) {
    alert('Carrito eliminado');
    localStorage.removeItem('cartSessionId');
    clearCart();
    router.push('/menu');
  } else {
    alert('Error al eliminar: ' + result.error);
  }
};
</script>

