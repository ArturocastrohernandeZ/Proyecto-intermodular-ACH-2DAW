# Plan tecnico

## Tecnologias

- PHP.
- Laravel.
- Laravel Sanctum.
- API REST.

## Arquitectura

La ruta GET /api/user se encuentra definida en
backend-despliegue/routes/api.php.

## Decisiones tecnicas

- Proteger la ruta mediante auth:sanctum.
- Obtener el usuario mediante request()->user(),
  utilizando el objeto Request de Laravel.
- Utilizar respuestas JSON en las peticiones a la API.
- No modificar las rutas ni el sistema de autenticacion.

## Seguridad

No exponer credenciales ni datos de otros usuarios.

## Comprobaciones

Verificar el acceso autenticado y el rechazo de
peticiones no autenticadas.
