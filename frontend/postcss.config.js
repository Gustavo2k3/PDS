// postcss.config.js
/*export default {
  plugins: {
    // ESTA CHAVE É OBRIGATÓRIA PARA TAILWIND V4:
    '@tailwindcss/postcss': {}, 
    'autoprefixer': {},
  },
};*/


// postcss.config.js
export default { 
  plugins: {
    '@tailwindcss/postcss': {}, // CORRETO para v4
    'autoprefixer': {},
  },
};