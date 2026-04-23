<template>
  <div class="antialiased max-w-[95%] md:max-w-[90%] lg:max-w-[85%] py-1 sm:py-4 px-9 mx-auto pt-28">
    
    
    <div v-if="cart.length === 0" class="flex flex-col items-center justify-center py-20 gap-4">
  
  <!-- Ícono carrito -->
  <div class="relative mb-2">
    <svg class="w-24 h-24 text-gray-200 dark:text-gray-700" fill="currentColor" viewBox="0 0 24 24">
      <path d="M7 18c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm10 0c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2zm-1.45-5c.75 0 1.41-.41 1.75-1.03l3.58-6.49A1 1 0 0020 4H5.21L4.27 2H1v2h2l3.6 7.59-1.35 2.44C4.52 15.37 5.48 17 7 17h12v-2H7.42l1.1-2h7.03z"/>
    </svg>
    <!-- Emoji pizza como acento -->
    <span class="absolute bottom-1 right-1 text-lg">🍕</span>
  </div>

  <!-- Texto -->
  <h2 class="text-2xl font-semibold text-gray-800 dark:text-white">
    Tu carrito está vacío
  </h2>
  <p class="text-sm text-gray-500 dark:text-gray-400 text-center max-w-xs leading-relaxed">
    Parece que aún no has añadido nada al carrito.<br>
    ¡Nuestras pizzas artesanales te están esperando!
  </p>

  <!-- Botón -->
  <router-link
    to="/menu"
    class="mt-2 inline-flex items-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] text-white text-sm font-medium px-6 py-3 rounded-full transition-all duration-200 hover:scale-[1.03]"
  >
    Explorar el Menú
    <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
      <path d="M5 12h14M12 5l7 7-7 7"/>
    </svg>
  </router-link>

</div>
    
    <div v-else>
      <div class="grid grid-cols-4 font-bold py-4 border-b-2 border-gray-300">
        <span>Producto</span>
        <span>Cantidad</span>
        <span>Precio</span>
        <span>Subtotal</span>
      </div>
      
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
      
      <div class="flex justify-end py-8">
        <div class="w-1/3">
          <div class="flex justify-between py-2">
            <span class="font-bold">Total:</span>
            <span class="font-bold">${{ totalPrice.toFixed(2) }}</span>
          </div>
          
          <button 
            @click="checkout" 
            class="w-full py-3 bg-black text-white rounded-full"
          >
            Finalizar compra
          </button>
        </div>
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

  const sessionId = localStorage.getItem('cartSessionId');

  
  alert('¡Compra realizada con éxito!');
  clearCart();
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

