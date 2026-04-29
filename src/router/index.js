import { createRouter, createWebHistory } from 'vue-router';
import Home from '../pages/Home.vue';
import Menu from '../pages/Menu.vue';
import Cart from '../pages/Cart.vue';
import About from '../pages/About.vue';
import Checkout from '@/pages/Checkout.vue';

const routes = [
    { path: '/', name: 'Home', component: Home },
    { path: '/menu', name: 'Menu', component: Menu },
    { path: '/about', name: 'About', component: About },
    { path: '/cart', name: 'Cart', component: Cart },
    { path: '/checkout', name: 'Checkout', component: Checkout },
    { 
        path: '/product/:id', 
        name: 'ViewProduct', 
        component: () => import('@/components/common/ViewProduct.vue'), 
        props: true
    }
];

const router = createRouter({
    history: createWebHistory(),
    routes,
});

export default router;