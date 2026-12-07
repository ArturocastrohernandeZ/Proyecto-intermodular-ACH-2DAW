## Context

El frontend utiliza Vue 3 y consume una API REST
desarrollada con Laravel.

## Goals / Non-Goals

- Documentar el formulario de saludo.
- Definir los estados de carga, resultado y error.
- No modificar la aplicacion existente.

## Decisions

- Utilizar ref() para gestionar el estado reactivo.
- Utilizar helloService.js para las peticiones HTTP.
- Utilizar fetch() para comunicarse con el backend.
- Mostrar resultados mediante HelloResult.vue.
- Utilizar try, catch y finally para gestionar la peticion.

## Risks / Trade-offs

- El funcionamiento depende de la disponibilidad del backend.
- La URL de la API debe estar configurada correctamente.
- Los errores de peticion muestran un mensaje generico.
