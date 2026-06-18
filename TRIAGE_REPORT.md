Hallazgos del Triage Técnico 

  SAMUEL PUERTO 3203084 

 

1. Arquitectura fuertemente acoplada Revisando el código, es evidente que empaquetaron absolutamente todo dentro del método do_POST. La gestión de la red HTTP, las reglas de negocio y la lectura/escritura del archivo JSON conviven en el mismo bloque. Esto vuelve el sistema un dolor de cabeza para mantener o escalar a futuro, y rompe por completo el principio de Responsabilidad Única. 

 

2. Riesgo de fraude por montos inválidos El sistema actual se "traga" los datos sin validar. No hay ningún filtro que revise si el monto de la transferencia es cero, un texto o un número negativo. Si un atacante nos manda un payload con un monto de -50000, la matemática del sistema terminaría sumándole esa cantidad a su cuenta en lugar de restarla. Es una vulnerabilidad lógica muy grave. 

 

3. Transferencias "ciegas" a cuentas bloqueadas Hay un hueco en las reglas de negocio financieras: el código sí se asegura de que la cuenta de origen esté "ACTIVA", pero ignora completamente el estado de la cuenta destino. Al hacer la prueba, vimos que es posible transferirle fondos a cuentas que figuran como "BLOQUEADAS" en la base de datos. Esto violaría las normativas de cumplimiento de cualquier Fintech. 

 

4. Choque de datos por concurrencia (Condiciones de carrera) El uso de time.sleep(0.5) en medio del flujo de lectura y escritura del archivo JSON es una bomba de tiempo. Si entran dos peticiones exactamente al mismo tiempo, ambos hilos leerán el mismo saldo inicial, y el que se guarde de último sobrescribirá los datos del primero. En un entorno real, esto significa perder dinero en el limbo o registrar transacciones fantasmas. 

 

5. Rutas de administrador expuestas al público El endpoint /api/v1/accounts/admin/bypass-status está totalmente desprotegido. Cualquier persona que intercepte o descubra esta ruta puede mandar un JSON y cambiar el estado de cualquier cuenta (bloquear a usuarios legítimos o desbloquear estafadores) porque el servidor no exige ni un solo token de autorización. Un fallo de seguridad estructural tremendo.
