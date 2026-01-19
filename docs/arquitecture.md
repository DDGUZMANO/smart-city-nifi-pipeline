# Arquitectura del Proyecto

## Visión General

El proyecto **Smart City Data Pipeline** está diseñado para simular
la ingesta y procesamiento de datos provenientes de sensores urbanos
(CO₂ y temperatura), utilizando Apache NiFi como motor central
de integración de datos.

La arquitectura sigue un enfoque modular y escalable, permitiendo
la incorporación de nuevas fuentes de datos y destinos en el futuro.

---

## Arquitectura de Alto Nivel

[Sensor Simulado]
        |
        v
[Apache NiFi]
        |
        |--> [PostgreSQL]
        |
        v
[Google Cloud Storage]

---

## Componentes

### Sensor (Simulado)
- Genera datos de mediciones ambientales (CO₂, temperatura, timestamp).
- Los datos se generan inicialmente en formato CSV / JSON.

### Apache NiFi
- Orquesta la ingesta y el procesamiento de los datos.
- Realiza validaciones básicas, transformaciones y enruta la información.
- Gestiona errores, colas y trazabilidad mediante FlowFiles y Provenance.

### PostgreSQL
- Almacena datos estructurados para consultas y análisis históricos.
- Permite validar integridad y persistencia relacional.

### Google Cloud Storage
- Actúa como Data Lake.
- Almacena datos crudos (raw) y procesados (processed).

---

## Consideraciones de Diseño

- Apache NiFi se ejecuta en contenedores Docker.
- La arquitectura permite evolucionar hacia procesamiento en streaming.
- La integración con GCP se realiza mediante Service Accounts.
