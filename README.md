# Smart City Data Pipeline – Apache NiFi & Cloud Integration

Este proyecto implementa un pipeline de datos robusto para una ciudad inteligente, diseñado para la ingesta, validación y distribución de métricas ambientales (CO₂ y temperatura) en tiempo casi real. 

El sistema destaca por su arquitectura híbrida, integrando componentes locales dockerizados con servicios escalables en la nube (GCP).

---

## 🏗️ Arquitectura del Sistema

El flujo de datos sigue un patrón de diseño orientado a eventos:
* **Ingesta**: Captura de eventos desde sensores simulados en formato JSON/CSV.
* **Validación y Tipado**: Uso de `ValidateRecord` con esquemas **Avro** para garantizar la integridad de los datos antes del almacenamiento.
* **Persistencia Híbrida**: 
    * **Local**: Almacenamiento relacional en **PostgreSQL 15** para consultas operativas y dashboards locales.
    * **Cloud**: Carga automatizada a **Google Cloud Storage** para analítica avanzada y persistencia a largo plazo.

---

## 🛠️ Stack Tecnológico

* **Orquestador**: Apache NiFi 2.0.0 (ejecutándose sobre Java 11) [cite: 2026-01-14].
* **Base de Datos**: PostgreSQL 15.
* **Cloud**: Google Cloud Platform (GCS).
* **Infraestructura**: Docker & Docker Compose.
* **Seguridad**: Gestión de secretos mediante variables de entorno (`.env`).

---

## 🛡️ Características de Resiliencia y Seguridad

### 1. Control de Flujo (Backpressure)
Se han configurado umbrales de **Backpressure** en las conexiones críticas. Esto evita el desbordamiento de memoria RAM al pausar automáticamente los procesadores de ingesta si el destino (GCP) presenta latencia o caídas temporales.

### 2. Aislamiento de Credenciales
* Desacoplamiento de claves sensibles de NiFi mediante archivos `.env`.
* Gestión de Service Accounts de GCP montadas como volúmenes de solo lectura en contenedores Docker.

---

## 📊 Evidencia de Funcionamiento

### Flujo en Apache NiFi
El pipeline procesa eventos activamente, distribuyéndolos de forma balanceada hacia la base de datos y el almacenamiento en la nube.

![Pipeline de NiFi](./screenshots/nifi-flow.png)

### Almacenamiento en Google Cloud Storage
Confirmación de archivos JSON generados y almacenados con éxito en el bucket `data-sensores-smartcity-2026`.

![Objetos en GCP Bucket](./screenshots/gcp-storage.png)

---

## 🚀 Despliegue

1. **Configurar el entorno**: Crea un archivo `.env` basado en el archivo de ejemplo con tus credenciales.
2. **Levantar servicios**:
   ```bash
   docker-compose up -d