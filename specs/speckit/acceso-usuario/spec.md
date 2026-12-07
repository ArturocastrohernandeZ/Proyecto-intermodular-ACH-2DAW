# Especificacion: Acceso al usuario autenticado

## Objetivo y contexto

Permitir consultar los datos del usuario autenticado
mediante una ruta protegida del backend Laravel.

## Requisitos funcionales

- FR-001: Disponer del endpoint GET /api/user.
- FR-002: Requerir autenticacion mediante Laravel Sanctum.
- FR-003: Devolver los datos del usuario autenticado.
- FR-004: Impedir el acceso a usuarios no autenticados.

## Criterios de aceptacion

- CA-001: Una peticion correctamente autenticada
  devuelve HTTP 200 y los datos del usuario.
- CA-002: Una peticion sin autenticacion que solicita
  JSON devuelve HTTP 401.
- CA-003: El usuario solamente obtiene sus propios datos.

## Casos limite y errores

- Peticion sin credenciales.
- Credenciales incorrectas o revocadas.
- Sesion no valida.

## Alcance

Se documenta la ruta existente en routes/api.php.
No se incluye un nuevo sistema de login o registro.
