# formulario-saludo Specification

## Purpose

TBD - created by archiving change formulario-saludo. Update Purpose after archive.

## Requirements

### Requirement: Formulario de saludo

El sistema SHALL permitir solicitar un saludo
mediante un formulario con un nombre opcional.

#### Scenario: Envio con nombre

- **WHEN** el usuario introduce un nombre y pulsa Saludar
- **THEN** se solicita el saludo al backend
- **AND** se muestra el mensaje recibido

#### Scenario: Envio sin nombre

- **WHEN** el usuario envia el formulario vacio
- **THEN** se solicita un saludo generico

### Requirement: Estado de carga

El sistema SHALL informar al usuario mientras
se realiza la peticion.

#### Scenario: Peticion en curso

- **WHEN** se inicia una peticion
- **THEN** el boton muestra el estado de carga
- **AND** el boton permanece deshabilitado

#### Scenario: Peticion finalizada

- **WHEN** finaliza la peticion
- **THEN** el boton vuelve a estar habilitado

### Requirement: Gestion de errores

El sistema SHALL informar al usuario cuando
no se pueda obtener una respuesta correcta.

#### Scenario: Backend no disponible

- **WHEN** falla la peticion al backend
- **THEN** se muestra un mensaje de error

#### Scenario: Nueva peticion

- **WHEN** el usuario vuelve a enviar el formulario
- **THEN** se limpian los mensajes y errores anteriores
