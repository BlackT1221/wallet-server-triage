# 🏦 SecureWallet - Auditoría y Refactorización Nivel Avanzado

## 👥 Integrantes

- Yeison Moreno
- Kevin Larrota
- Juan Cuadros
- Harold Olivera

**Ficha ADSO:** 3203084

---

# 📋 Descripción del Proyecto

Este proyecto consiste en la auditoría, análisis y refactorización del sistema SecureWallet, un microservidor de transacciones financieras desarrollado en Python.

El objetivo fue identificar vulnerabilidades de seguridad, problemas de concurrencia y fallos de arquitectura para posteriormente aplicar principios de Clean Architecture, modularización y protección de endpoints críticos.

---

# 🚨 Hallazgos de Auditoría

## 1. Violación del Principio de Responsabilidad Única

El archivo original `wallet-server.py` concentraba:

- Lógica HTTP
- Reglas de negocio
- Persistencia
- Seguridad

### Impacto

Dificulta el mantenimiento y aumenta el riesgo de errores.

---

## 2. Ausencia de Control de Concurrencia

Las transferencias financieras escribían directamente sobre el archivo JSON.

### Impacto

Posible corrupción de datos y pérdida de dinero bajo múltiples solicitudes simultáneas.

---

## 3. Endpoint Administrativo Sin Protección

La ruta:

`/api/v1/accounts/admin/bypass-status`

permitía modificar estados de cuentas sin autenticación.

### Impacto

Acceso no autorizado a operaciones críticas.

---

## 4. Validación Insuficiente de Datos

No existía validación robusta para montos negativos o datos malformados.

### Impacto

Posibles inconsistencias financieras.

---

## 5. Acoplamiento Alto

Toda la lógica estaba centralizada en un único archivo.

### Impacto

Escalabilidad limitada y dificultad para pruebas.

---

# 🏗️ Arquitectura Implementada

Se reorganizó el proyecto utilizando una arquitectura por capas.

```text
wallet-server-triage/
│
├── controllers/
├── services/
├── repositories/
├── middlewares/
├── docs/
├── data/
├── app.py
└── wallet-server.py

## Evidencia 1 - Fork del repositorio

wallet-server-triage/image-1.png

---

## Evidencia 2 - Historial de commits

wallet-server-triage/image-2.png

---

## Evidencia 3 - Ejecución inicial del proyecto

![alt text](image.png)