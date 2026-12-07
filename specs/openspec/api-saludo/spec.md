# api-saludo Specification

## Purpose

TBD - created by archiving change api-saludo. Update Purpose after archive.

## Requirements

### Requirement: Endpoint de saludo

El sistema SHALL proporcionar un endpoint GET /api/hello
que devuelva un saludo en formato JSON.

#### Scenario: Saludo sin nombre

- **WHEN** se realiza GET /api/hello
- **THEN** devuelve HTTP 200
- **AND** devuelve {"message":"Hello World"}

#### Scenario: Saludo personalizado

- **WHEN** se realiza GET /api/hello?name=Arturo
- **THEN** devuelve HTTP 200
- **AND** devuelve {"message":"Hello World Arturo"}

#### Scenario: Nombre vacio

- **WHEN** el parametro name esta vacio
- **THEN** devuelve {"message":"Hello World"}

#### Scenario: Nombre con espacios

- **WHEN** el nombre contiene espacios al principio y al final
- **THEN** elimina los espacios exteriores antes de generar el saludo

#### Scenario: Nombre formado solo por espacios

- **WHEN** el parametro name contiene solamente espacios
- **THEN** devuelve {"message":"Hello World"}
