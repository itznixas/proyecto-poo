<template>
  <div class="max-w-2xl mx-auto px-6 md:px-10 pt-24 pb-20">

    <div class="text-center mb-10">
      <h1 class="font-serif text-4xl sm:text-5xl font-semibold text-gray-900 dark:text-white mb-3">
        Completa tu pedido
      </h1>
      <p class="text-gray-500 dark:text-gray-400 text-base">
        Solo unos pasos más para disfrutar del sabor de tu barrio.
      </p>
    </div>

    <div class="bg-white dark:bg-gray-900 border border-black/10 dark:border-white/10 rounded-2xl p-8 flex flex-col gap-6">

      <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
        <div class="flex flex-col gap-2">
          <label class="text-xs font-semibold uppercase tracking-widest text-gray-500 dark:text-gray-400">
            Nombre Completo
          </label>
          <input
            v-model="form.name"
            type="text"
            placeholder="Ej. Juan Pérez"
            class="w-full px-4 py-3 rounded-xl border border-black/10 dark:border-white/10 bg-transparent text-gray-900 dark:text-white placeholder:text-gray-300 dark:placeholder:text-gray-600 text-sm focus:outline-none focus:border-[#D85A30] transition-colors"
          />
        </div>
        <div class="flex flex-col gap-2">
          <label class="text-xs font-semibold uppercase tracking-widest text-gray-500 dark:text-gray-400">
            Teléfono
          </label>
          <input
            v-model="form.phone"
            type="tel"
            placeholder="+57 300 123 4567"
            class="w-full px-4 py-3 rounded-xl border border-black/10 dark:border-white/10 bg-transparent text-gray-900 dark:text-white placeholder:text-gray-300 dark:placeholder:text-gray-600 text-sm focus:outline-none focus:border-[#D85A30] transition-colors"
          />
        </div>
      </div>

      <div class="flex flex-col gap-2">
        <label class="text-xs font-semibold uppercase tracking-widest text-gray-500 dark:text-gray-400">
          Dirección de Entrega
        </label>
        <div class="relative">
          <svg class="absolute left-4 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-300 dark:text-gray-600 pointer-events-none" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
            <path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0118 0z"/>
            <circle cx="12" cy="10" r="3"/>
          </svg>
          <input
            v-model="form.address"
            type="text"
            placeholder="Calle, número y departamento"
            class="w-full pl-11 pr-4 py-3 rounded-xl border border-black/10 dark:border-white/10 bg-transparent text-gray-900 dark:text-white placeholder:text-gray-300 dark:placeholder:text-gray-600 text-sm focus:outline-none focus:border-[#D85A30] transition-colors"
          />
        </div>
      </div>

      <div class="flex flex-col gap-2">
        <label class="text-xs font-semibold uppercase tracking-widest text-gray-500 dark:text-gray-400">
          Mensaje para WhatsApp
        </label>
        <textarea
          v-model="form.message"
          rows="4"
          placeholder="Instrucciones especiales para el repartidor o detalles de tu pedido..."
          class="w-full px-4 py-3 rounded-xl border border-black/10 dark:border-white/10 bg-transparent text-gray-900 dark:text-white placeholder:text-gray-300 dark:placeholder:text-gray-600 text-sm focus:outline-none focus:border-[#D85A30] transition-colors resize-none"
        />
        <p class="flex items-center gap-1.5 text-xs text-gray-400 dark:text-gray-500">
          <svg class="w-3.5 h-3.5 shrink-0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
            <circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/>
          </svg>
          Te contactaremos por WhatsApp para confirmar los detalles finales.
        </p>
      </div>

      <button
        @click="confirmOrder"
        :disabled="isSubmitting"
        class="w-full flex items-center justify-center gap-2 bg-[#D85A30] hover:bg-[#993C1D] disabled:opacity-60 disabled:cursor-not-allowed text-white font-semibold text-base py-4 rounded-xl transition-all duration-200 hover:scale-[1.01] mt-2"
      >
        {{ isSubmitting ? 'Enviando...' : 'Confirmar Pedido' }}
        <svg v-if="!isSubmitting" class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
          <path d="M5 12h14M12 5l7 7-7 7"/>
        </svg>
      </button>

      <p class="text-xs text-gray-400 dark:text-gray-500 text-center -mt-2">
        Al confirmar, aceptas nuestros
        <a href="#" class="underline hover:text-[#D85A30] transition-colors">términos de servicio</a>.
      </p>
    </div>

    <div class="mt-8 rounded-2xl overflow-hidden bg-gray-900 dark:bg-black flex flex-col sm:flex-row items-stretch min-h-[220px]">
      <div class="flex flex-col justify-center gap-3 p-8 flex-1">
        <p class="text-xs font-semibold uppercase tracking-widest text-[#D85A30]">¿Algo más?</p>
        <h2 class="font-serif text-2xl sm:text-3xl font-semibold text-white leading-snug">
          No olvides el postre
        </h2>
        <p class="text-sm text-gray-400 leading-relaxed max-w-xs">
          Agrega nuestro famoso Tiramisú artesanal a tu orden por un precio especial.
        </p>
        <router-link to="/menu"
          class="text-xs font-semibold uppercase tracking-widest text-white border-b border-white/30 hover:border-[#D85A30] hover:text-[#D85A30] w-max transition-colors pb-0.5 mt-1">
          Ver Promociones
        </router-link>
      </div>
      <div class="sm:w-64 h-48 sm:h-auto overflow-hidden">
        <img src="/imgs/postre.png" alt="Postre especial" class="w-full h-full object-cover" />
      </div>
    </div>

  </div>
</template>

<script setup>
import { ref } from 'vue';
import { cart, totalPrice, clearCart } from '@/stores/cart';
import { useRouter } from 'vue-router';
import axios from 'axios';

const router = useRouter();
const isSubmitting = ref(false);
const API = 'http://localhost:5000';

const form = ref({
  name: '',
  phone: '',
  address: '',
  message: '',
});
const confirmOrder = async () => {
  if (!form.value.name || !form.value.phone || !form.value.address) {
    alert('Por favor completa nombre, teléfono y dirección.');
    return;
  }
  if (cart.value.length === 0) {
    alert('Tu carrito está vacío.');
    return;
  }

  isSubmitting.value = true;

  let clientId = null;
  let orderId = null;

  try {

    const clientRes = await axios.post(`${API}/client/create`, {
      name: form.value.name,
      phone: parseInt(form.value.phone.replace(/\D/g, '')),
      address: form.value.address,
    });
    clientId = clientRes.data.id;
    console.log('✅ Cliente creado ID:', clientId);

    if (!clientId) throw new Error('No se obtuvo el ID del cliente');

    const orderRes = await axios.post(`${API}/order/create`, {
      client: { id: clientId },
      total: parseFloat(totalPrice.value.toFixed(2)),
      message_whatsapp: form.value.message || '',
    });
    console.log('Respuesta orden:', JSON.stringify(orderRes.data, null, 2));
    orderId = orderRes.data.id;
    console.log('✅ Orden creada ID:', orderId);

    if (!orderId) throw new Error('No se obtuvo el ID de la orden');

    await Promise.all(
      cart.value.map(product =>
        axios.post(`${API}/order-details/create`, {
          orders_id: orderId,
          products_id: product.id,
          count: product.quantity,
          unit_price: parseFloat(parseFloat(product.price).toFixed(2)),
          subtotal: parseFloat((parseFloat(product.price) * product.quantity).toFixed(2)),
        })
      )
    );
    console.log('✅ Detalles creados');


    const items = cart.value
      .map(p => `• ${p.name} x${p.quantity} - $${(parseFloat(p.price) * p.quantity).toFixed(2)}`)
      .join('\n');

    const mensaje = encodeURIComponent(
      `🍕 *Nuevo pedido - PizzaDelBarrio*\n\n` +
      `👤 *Nombre:* ${form.value.name}\n` +
      `📞 *Teléfono:* ${form.value.phone}\n` +
      `📍 *Dirección:* ${form.value.address}\n\n` +
      `*Productos:*\n${items}\n\n` +
      `💰 *Total: $${totalPrice.value.toFixed(2)}*` +
      (form.value.message ? `\n\n📝 *Nota:* ${form.value.message}` : '')
    );

    window.open(`https://wa.me/573147983780?text=${mensaje}`, '_blank');

  
    clearCart();
    router.push('/');

  } catch (error) {
    console.error('❌ Error:', error.message);
    console.log('Detalle FastAPI:', JSON.stringify(error.response?.data, null, 2));
    const msg = error.response?.data?.detail?.[0]?.msg
      || error.response?.data?.detail
      || error.message
      || 'Error al procesar el pedido.';
    alert(msg);
  } finally {
    isSubmitting.value = false;
  }
};
</script>