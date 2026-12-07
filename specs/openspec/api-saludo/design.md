## Context

El backend del proyecto intermodular utiliza Laravel
y dispone de un endpoint REST para generar saludos.

## Goals / Non-Goals

- Definir el comportamiento del endpoint.
- Mantener la comunicacion mediante JSON.
- No modificar el codigo existente.
- No utilizar bases de datos para generar el saludo.

## Decisions

- Utilizar una ruta GET definida en routes/api.php.
- Utilizar HelloController para gestionar la peticion.
- Obtener el parametro name desde la query.
- Utilizar trim() para eliminar espacios exteriores.
- Devolver la respuesta mediante response()->json().

## Risks / Trade-offs

- El nombre es opcional.
- Los nombres vacios generan un saludo generico.
- La validacion de parametros no escalares no esta
  definida en el controlador actual.
