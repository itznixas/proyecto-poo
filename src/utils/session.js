import axios from "axios";
import { v4 as uuidv4 } from 'uuid';

const getSessionId = () => {
    let sessionId = localStorage.getItem('cartSessionId');
    if (!sessionId || sessionId === 'undefined') {
        sessionId = uuidv4();
        localStorage.setItem('cartSessionId', sessionId);
    }
    return sessionId;
};

const createCart = async () => {
    const sessionId = getSessionId();
    try {
        const response = await axios.post('http://localhost:5000/cart/create', {
            session_id: sessionId
        });

        return {
            success: true,
            cartId: response.data.cart_id,
            sessionId,
        };
    } catch (error) {
        if (error.response?.status === 400) {
            return {
                success: true,
                cartAlreadyExists: true,
                sessionId,
                message: error.response.data.detail
            };
        } else if (error.response?.status === 422) {
            return {
                success: false,
                error: 'Error de validación',
                details: error.response.data.detail
            };
        }

        return { success: false, error: error.message };
    }
};

const getCart = async (cartId) => {
    try {
        const response = await axios.get(`http://localhost:5000/cart/${cartId}`);
        return { success: true, cart: response.data };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.detail || 'Error al obtener el carrito'
        };
    }
};

const updateCart = async (cartId, items) => {
    try {
        const response = await axios.put(`http://localhost:5000/cart/${cartId}`, {
            cart_items: items.map(item => ({
                product_id: item.id,
                quantity: item.quantity
            }))
        });

        return {
            success: true,
            ...response.data
        };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.detail || 'Error al actualizar carrito'
        };
    }
};

const deleteCart = async (cartId) => {
    try {
        await axios.delete(`http://localhost:5000/cart/${cartId}`);
        return { success: true };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.detail || 'Error al eliminar carrito'
        };
    }
};

const addToCart = async (items) => {
    const sessionId = getSessionId();
    try {
        const response = await axios.post('http://localhost:5000/cart/add', {
            session_id: sessionId,
            cart_items: items.map(item => ({
                product_id: item.id,
                quantity: item.quantity
            }))
        });

        return {
            success: true,
            ...response.data
        };
    } catch (error) {
        return {
            success: false,
            error: error.response?.data?.detail || error.message
        };
    }
};

export default createCart;
export { getCart, updateCart, deleteCart, addToCart };
