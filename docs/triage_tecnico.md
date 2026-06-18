# TRIAGE TÉCNICO - SecureWallet

## Hallazgo 1: Condición de carrera

La transferencia financiera lee y escribe el archivo JSON sin mecanismos de sincronización, permitiendo que múltiples solicitudes simultáneas alteren los saldos de manera inconsistente.

Impacto:

* Doble gasto.
* Corrupción de datos.
* Pérdidas financieras.

## Hallazgo 2: Endpoint administrativo sin autenticación

El endpoint `/api/v1/accounts/admin/bypass-status` permite modificar estados de cuentas sin validación de identidad.

Impacto:

* Escalada de privilegios.
* Manipulación de cuentas.

## Hallazgo 3: Falta de validación de montos

Los montos pueden ser negativos, nulos o contener valores inválidos.

Impacto:

* Alteración fraudulenta de saldos.
* Errores de ejecución.

## Hallazgo 4: Validación incompleta de estados

Solo se valida el estado de la cuenta origen, permitiendo transferencias hacia cuentas bloqueadas.

Impacto:

* Incumplimiento de reglas financieras.

## Hallazgo 5: Acoplamiento excesivo

La lógica HTTP, negocio y persistencia se encuentran en una sola clase.

Impacto:

* Baja mantenibilidad.
* Escalabilidad limitada.
