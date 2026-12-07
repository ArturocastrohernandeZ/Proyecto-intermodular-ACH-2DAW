# Plan tecnico

## Tecnologias

- Vue 3.
- Vue Router.
- Vite.

## Arquitectura

- src/router/index.js: configuracion de rutas.
- src/views/HomeView.vue: pagina principal.
- src/views/HelloView.vue: formulario de saludo.

## Decisiones tecnicas

- Utilizar createRouter y createWebHistory.
- Utilizar RouterLink para navegar entre vistas.
- Cargar HelloView de forma diferida.
- Mantener la estructura actual del frontend.

## Limitaciones

La configuracion del servidor debe permitir el acceso
directo a las rutas de la aplicacion.
