import axios from 'axios';

axios.get('http://localhost:5000/product/products').then((response) => {  
    console.log(response.data);
    }).
    catch((error) => {
        console.error('Error fetching data:', error);
    });
    