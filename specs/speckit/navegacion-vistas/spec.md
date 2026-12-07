# Especificacion: Navegacion entre vistas

## Objetivo y contexto

Permitir al usuario navegar entre la pagina principal
y el formulario de saludo del frontend.

## Requisitos funcionales

- FR-001: Disponer de una pagina principal en /.
- FR-002: Disponer de una vista de saludo en /hello.
- FR-003: Permitir acceder al formulario desde la pagina principal.
- FR-004: Navegar entre vistas sin recargar toda la aplicacion.

## Criterios de aceptacion

- CA-001: Al acceder a / se muestra HomeView.
- CA-002: Al acceder a /hello se muestra HelloView.
- CA-003: Al pulsar Ir al saludo se abre el formulario.
- CA-004: La URL cambia al navegar entre las vistas.

## Casos limite y errores

- Acceso directo a una ruta.
- Recarga del navegador en /hello.
- Acceso a una ruta inexistente.

El tratamiento de rutas inexistentes no esta definido
en el router actual.

La recarga directa depende de la configuracion
del servidor web.

## Alcance

Documentar la navegacion existente sin modificar
el codigo del frontend.
