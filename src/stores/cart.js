import { ref } from 'vue';

const initCart = () => {
  try {
    const storedCart = localStorage.getItem('cart');
    return storedCart ? JSON.parse(storedCart) : [];
  } catch (e) {
    console.error('Error parsing cart from localStorage:', e);
    return [];
  }
};

const initTotalItems = () => {
  try {
    const stored = localStorage.getItem('totalItems');
    return stored ? parseInt(stored, 10) : 0;
  } catch (e) {
    console.error('Error parsing totalItems from localStorage:', e);
    return 0;
  }
};

const initTotalPrice = () => {
  try {
    const stored = localStorage.getItem('totalPrice');
    return stored ? parseFloat(stored) : 0;
  } catch (e) {
    console.error('Error parsing totalPrice from localStorage:', e);
    return 0;
  }
};

export const cart = ref(initCart());
export const totalItems = ref(initTotalItems());
export const totalPrice = ref(initTotalPrice());

const updateLocalStorage = () => {
  try {
    localStorage.setItem('cart', JSON.stringify(cart.value));
    localStorage.setItem('totalItems', totalItems.value.toString());
    localStorage.setItem('totalPrice', totalPrice.value.toString());
  } catch (e) {
    console.error('Error saving to localStorage:', e);
  }
};

export const addToCart = (product) => {
  if (!product || !product.id) return;
  
  const validProduct = {
    id: product.id,
    name: product.name || '',
    description: product.description || '',
    url: product.url || '',
    price: parseFloat(product.price) || 0,
    quantity: 1
  };
  
  const existingProduct = cart.value.find(item => item.id === validProduct.id);
  if (existingProduct) {
    existingProduct.quantity += 1;
  } else {
    cart.value.push(validProduct);
  }

  totalItems.value += 1;
  totalPrice.value += validProduct.price;
  
  updateLocalStorage();
};

export const incrementQuantity = (id) => {
  const product = cart.value.find(item => item.id === id);
  if (product) {
    product.quantity += 1;
    totalItems.value += 1;
    totalPrice.value += parseFloat(product.price) || 0;
    updateLocalStorage();
  }
};

export const decrementQuantity = (id) => {
  const product = cart.value.find(item => item.id === id);
  if (product && product.quantity > 1) {
    product.quantity -= 1;
    totalItems.value -= 1;
    totalPrice.value -= parseFloat(product.price) || 0;
    updateLocalStorage();
  } else if (product && product.quantity === 1) {
    // Remove product when quantity reaches 0
    cart.value = cart.value.filter(item => item.id !== id);
    totalItems.value -= 1;
    totalPrice.value -= parseFloat(product.price) || 0;
    updateLocalStorage();
  }
};

export const clearCart = () => {
  cart.value = [];
  totalItems.value = 0;
  totalPrice.value = 0;
  
  localStorage.removeItem('cart');
  localStorage.removeItem('totalItems');
  localStorage.removeItem('totalPrice');
};