# Documento de Planificación — Portfolio Tracker

## Índice

1. [Problema](#1-problema)
2. [Dominio](#2-dominio)
3. [Objetivos](#3-objetivos)
4. [Alcance](#4-alcance)
5. [Historias de usuario](#5-historias-de-usuario)
6. [Requisitos funcionales](#6-requisitos-funcionales)
7. [Requisitos no funcionales](#7-requisitos-no-funcionales)
8. [Criterios de aceptación](#8-criterios-de-aceptación)
9. [Reglas de negocio](#9-reglas-de-negocio)
10. [Modelo entidad-relación](#10-modelo-entidad-relación)
11. [Diagrama entidad-relación](#11-diagrama-entidad-relación)
12. [Modelo relacional](#12-modelo-relacional)
13. [Arquitectura](#13-arquitectura)
14. [Reglas de cálculo financiero](#14-reglas-de-cálculo-financiero)
15. [Planificación por etapas](#15-planificación-por-etapas)
16. [Riesgos y mitigación](#16-riesgos-y-mitigación)
17. [Repositorio](#17-repositorio)

---

## 1. Problema

Una persona con inversiones en varios brókeres, plataformas financieras o diversas entidades no tiene una vista consolidada de su portafolio. Debe consultar cada aplicación por separado para conocer su estado general o, en su defecto, manejar un Excel donde cada nuevo movimiento requeriría la creación de tablas, gráficos y demás, lo que dificulta el análisis y la toma de decisiones.

---

## 2. Dominio

**Finanzas personales / gestión de inversiones.**

Contexto real donde el sistema opera: personas con inversiones distribuidas entre múltiples brókeres y plataformas financieras (acciones, ETF, cripto, bonos) que necesitan una vista consolidada de su portafolio.

---

## 3. Objetivos

### 3.1 Objetivo general
Desarrollar una aplicación web full stack que permita a un usuario consolidar, organizar y consultar sus inversiones distribuidas entre diferentes brókeres y plataformas financieras, facilitando el análisis y la toma de decisiones.

### 3.2 Objetivos específicos
1. Implementar autenticación y autorización de usuarios mediante JWT.
2. Permitir la gestión (CRUD) de plataformas financieras, activos y operaciones (compras/ventas).
3. Implementar el registro manual de precios actuales de los activos.
4. Calcular indicadores financieros básicos: capital invertido, valor actual, ganancia/pérdida y rendimiento porcentual.
5. Proveer un dashboard consolidado con indicadores generales y tarjetas por plataforma.
6. Proveer un listado consolidado de inversiones con búsqueda, filtro y ordenamiento.
7. Aplicar pruebas automatizadas (unitarias, de integración y end-to-end) sobre la lógica crítica.
8. Desplegar la aplicación en un entorno accesible públicamente.
9. Documentar el sistema: README, diagramas ER/UML, documentación de pruebas.

---

## 4. Alcance

### 4.1 MVP (imprescindible para la entrega)
- Autenticación (registro, login, JWT).
- CRUD de plataformas.
- CRUD de activos.
- CRUD de operaciones (compras; ventas como deseable).
- Registro manual de precios.
- Cálculos financieros (reglas del §14).
- Dashboard con indicadores generales y tarjetas por plataforma.
- Listado consolidado con búsqueda y filtro por plataforma.
- Tests unitarios de cálculos y endpoints críticos.
- Deploy en Railway (backend) + Vercel (frontend).
- README + diagramas.

### 4.2 Deseable (si el tiempo lo permite)
- Gráfico de evolución del portafolio.
- Ranking top 10/20 por rendimiento.
- Comisiones en el cálculo.
- Participaciones fraccionadas.
- Exportar a CSV.
- Ventas parciales con cálculo de precio promedio ponderado.

---

## 5. Historias de usuario

> Formato Scrum simplificado. Los criterios de aceptación se encuentran en la sección §8 y referencian el RF correspondiente.

| ID | Título | Como | Quiero | Para | Prioridad |
|---|---|---|---|---|---|
| HU-01 | Registro de usuario | usuario nuevo | registrarme en la plataforma | acceder a los servicios del sistema | Alta |
| HU-02 | Inicio de sesión | usuario registrado | iniciar sesión con mi email y contraseña | acceder a mi portafolio | Alta |
| HU-03 | Gestión de plataformas | usuario autenticado | registrar, editar y eliminar plataformas financieras | agrupar mis inversiones por origen | Alta |
| HU-04 | Gestión de activos | usuario autenticado | registrar, editar y eliminar activos dentro de una plataforma | llevar el control de mis posiciones | Alta |
| HU-05 | Registro de operaciones | usuario autenticado | registrar compras y ventas de activos | mantener actualizado mi portafolio | Alta |
| HU-06 | Registro de precios | usuario autenticado | registrar el precio actual de un activo | calcular el valor actual de mi posición | Alta |
| HU-07 | Dashboard consolidado | usuario autenticado | ver un resumen de todo mi portafolio | conocer mi estado financiero general | Alta |
| HU-08 | Listado consolidado | usuario autenticado | ver todos mis activos en una sola lista con búsqueda, filtro y ordenamiento | consultarlos y analizarlos | Media |
| HU-09 | Vista por plataforma | usuario autenticado | ver solo los activos de una plataforma | analizar el rendimiento de esa plataforma | Media |

---

## 6. Requisitos funcionales

| ID | Descripción | Prioridad | HU origen |
|---|---|---|---|
| RF-01 | El sistema debe permitir el registro de un usuario con nombre, email y contraseña. | Alta | HU-01 |
| RF-02 | El sistema debe validar que el email sea único. | Alta | HU-01 |
| RF-03 | El sistema debe validar que la contraseña tenga mínimo 8 caracteres. | Alta | HU-01 |
| RF-04 | El sistema debe almacenar la contraseña en formato hash (bcrypt). | Alta | HU-01 |
| RF-05 | El sistema debe permitir el inicio de sesión con email y contraseña, y devolver un token JWT. | Alta | HU-02 |
| RF-06 | El sistema debe permitir crear, listar, editar y eliminar plataformas del usuario autenticado. | Alta | HU-03 |
| RF-07 | El sistema debe permitir crear, listar, editar y eliminar activos dentro de una plataforma. | Alta | HU-04 |
| RF-08 | El sistema debe permitir registrar operaciones (compra/venta) con fecha, activo, cantidad, precio unitario y comisión opcional. | Alta | HU-05 |
| RF-09 | El sistema debe validar que la cantidad y el precio unitario sean mayores que cero. | Alta | HU-05 |
| RF-10 | El sistema debe permitir registrar el precio actual de un activo con fecha. | Alta | HU-06 |
| RF-11 | El sistema debe calcular la cantidad disponible por activo (compras − ventas). | Alta | HU-05 |
| RF-12 | El sistema debe calcular el precio promedio ponderado de compra por activo. | Alta | HU-05 |
| RF-13 | El sistema debe calcular el capital invertido actual, el valor actual, la ganancia/pérdida y el rendimiento porcentual por activo. | Alta | HU-07 |
| RF-14 | El sistema debe exponer un dashboard consolidado con los indicadores generales y las tarjetas por plataforma. | Alta | HU-07 |
| RF-15 | El sistema debe exponer un listado consolidado de inversiones con búsqueda por nombre/símbolo y filtro por plataforma. | Media | HU-08 |
| RF-16 | El sistema debe permitir ordenar el listado consolidado por nombre, precio actual, capital invertido, ganancia/pérdida y rendimiento. | Media | HU-08 |
| RF-17 | El sistema debe exponer una vista individual por plataforma con sus activos y sus indicadores. | Media | HU-09 |

---

## 7. Requisitos no funcionales

| ID | Categoría | Descripción | Métrica / criterio |
|---|---|---|---|
| RNF-01 | Seguridad | Las contraseñas deben almacenarse en formato hash (bcrypt) y nunca en texto plano. | Verificable por inspección de BD |
| RNF-02 | Seguridad | La autenticación debe implementarse con JWT con expiración. | Token expira en 30 min (configurable) |
| RNF-03 | Seguridad | Las rutas protegidas deben validar el token y el rol del usuario. | 401 sin token, 403 sin permisos |
| RNF-04 | Seguridad | Las consultas a la BD deben usar parámetros (prevención de SQL Injection). | Uso de SQLAlchemy ORM |
| RNF-05 | Rendimiento | Los listados deben paginarse. | Máximo 50 registros por página |
| RNF-06 | Rendimiento | Las columnas de búsqueda frecuente deben tener índices. | Índices en `email`, `simbolo`, `id_usuario` |
| RNF-07 | Mantenibilidad | El código debe seguir PEP 8 y PEP 257 (docstrings). | Revisión con `ruff` |
| RNF-08 | Mantenibilidad | La arquitectura debe separar responsabilidades por capas (models, schemas, services, routes). | Revisión estructural |
| RNF-09 | Disponibilidad | El sistema debe desplegarse en un entorno accesible públicamente. | URL viva (Railway + Vercel) |
| RNF-10 | Usabilidad | La interfaz debe ser responsiva y accesible (WCAG 2.1 AA). | Navegación por teclado, contraste, labels |

---

## 8. Criterios de aceptación

| ID | RF/HU asociado | Condición verificable |
|---|---|---|
| CA-01 | RF-01 | Al enviar nombre, email y contraseña válidos, el sistema crea el usuario y responde 201. |
| CA-02 | RF-02 | Al intentar registrar un email ya existente, el sistema responde 400 con mensaje de error. |
| CA-03 | RF-03 | Al enviar una contraseña de menos de 8 caracteres, el sistema responde 422. |
| CA-04 | RF-04 | La contraseña almacenada en BD es un hash (no texto plano). |
| CA-05 | RF-05 | Con credenciales válidas, el sistema devuelve un JWT válido; con inválidas, responde 401. |
| CA-06 | RF-06 | El usuario autenticado puede crear, listar, editar y eliminar sus propias plataformas; no puede ver las de otros usuarios. |
| CA-07 | RF-07 | El usuario autenticado puede crear, listar, editar y eliminar activos de sus plataformas. |
| CA-08 | RF-08 | El usuario autenticado puede registrar una operación válida y el sistema la persiste. |
| CA-09 | RF-09 | Al enviar cantidad ≤ 0 o precio ≤ 0, el sistema responde 422. |
| CA-10 | RF-10 | El usuario autenticado puede registrar un precio con fecha y el sistema lo persiste. |
| CA-11 | RF-11 | Con 3 compras de 10, 5 y 2 unidades y 1 venta de 4, la cantidad disponible es 13. |
| CA-12 | RF-12 | Con compras de 10 u @ 100 y 5 u @ 120, el precio promedio ponderado es 106.67. |
| CA-13 | RF-13 | Con cantidad disponible 13, precio promedio 106.67 y precio actual 130, capital invertido = 1386.71, valor actual = 1690, ganancia = 303.29, rendimiento = 21.87%. |
| CA-14 | RF-14 | El dashboard muestra los indicadores generales y las tarjetas por plataforma con los valores correctos. |
| CA-15 | RF-15 | El listado consolidado permite búsqueda por nombre/símbolo y filtro por plataforma. |
| CA-16 | RF-16 | El listado consolidado permite ordenar por las columnas especificadas. |
| CA-17 | RF-17 | La vista por plataforma muestra solo los activos de esa plataforma con sus indicadores. |

---

## 9. Reglas de negocio

| ID | Regla | Implementación |
|---|---|---|
| RN-01 | Un usuario solo puede ver y modificar sus propias plataformas, activos, operaciones y precios. | Filtro por `id_usuario` en todas las consultas. |
| RN-02 | El email del usuario es único. | Constraint `UNIQUE` en BD + validación en servicio. |
| RN-03 | La contraseña se almacena hasheada con bcrypt. | Passlib + bcrypt en el servicio de auth. |
| RN-04 | La cantidad disponible de un activo es compras − ventas. | Cálculo en la capa `portfolio/`. |
| RN-05 | El precio promedio de compra es ponderado por cantidad. | Cálculo en la capa `portfolio/`. |
| RN-06 | El precio actual es el último precio registrado para el activo (por fecha descendente). | Query `ORDER BY fecha DESC LIMIT 1`. |
| RN-07 | Si un activo no tiene precio actual registrado, se usa el precio promedio de compra como referencia (o se marca "sin precio actual"). | Regla documentada en el servicio. |
| RN-08 | Al eliminar el último activo de una plataforma, la plataforma se marca como inactiva (soft delete) o se elimina previa confirmación. | Decisión de diseño: **soft delete** para no perder historial. Se documenta. |
| RN-09 | Las operaciones de venta no pueden superar la cantidad disponible del activo. | Validación en el servicio de operaciones. |
| RN-10 | Una operación de venta sobre un activo sin compras previas se rechaza. | Validación en el servicio de operaciones. |

---

## 10. Modelo entidad-relación

### 10.1 Entidades

**USUARIO**
| Atributo | Tipo | Restricción |
|---|---|---|
| id_usuario | BIGSERIAL | PK |
| email | VARCHAR(255) | UNIQUE, NOT NULL |
| password_hash | VARCHAR(255) | NOT NULL |
| nombre | VARCHAR(150) | NOT NULL |
| creado_en | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

**PLATAFORMA**
| Atributo | Tipo | Restricción |
|---|---|---|
| id_plataforma | BIGSERIAL | PK |
| id_usuario | BIGINT | FK → USUARIO, NOT NULL |
| nombre | VARCHAR(100) | NOT NULL |
| tipo | VARCHAR(20) | NOT NULL |
| moneda_base | VARCHAR(3) | DEFAULT 'USD' |
| activo | BOOLEAN | DEFAULT TRUE |
| creado_en | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

**ACTIVO**
| Atributo | Tipo | Restricción |
|---|---|---|
| id_activo | BIGSERIAL | PK |
| id_plataforma | BIGINT | FK → PLATAFORMA, NOT NULL |
| simbolo | VARCHAR(20) | NOT NULL |
| nombre | VARCHAR(200) | NOT NULL |
| tipo | VARCHAR(20) | NOT NULL |
| moneda | VARCHAR(3) | DEFAULT 'USD' |
| creado_en | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

**OPERACION**
| Atributo | Tipo | Restricción |
|---|---|---|
| id_operacion | BIGSERIAL | PK |
| id_activo | BIGINT | FK → ACTIVO, NOT NULL |
| tipo | VARCHAR(10) | CHECK IN ('compra','venta') |
| fecha | DATE | NOT NULL |
| cantidad | NUMERIC(18,8) | CHECK > 0 |
| precio_unitario | NUMERIC(18,8) | CHECK > 0 |
| comision | NUMERIC(18,8) | DEFAULT 0 |
| creado_en | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

**PRECIO**
| Atributo | Tipo | Restricción |
|---|---|---|
| id_precio | BIGSERIAL | PK |
| id_activo | BIGINT | FK → ACTIVO, NOT NULL |
| fecha | TIMESTAMP | NOT NULL |
| precio | NUMERIC(18,8) | CHECK > 0 |
| creado_en | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP |

### 10.2 Relaciones y cardinalidades

| Origen | Relación | Destino | Cardinalidad |
|---|---|---|---|
| USUARIO | tiene | PLATAFORMA | 1:N |
| PLATAFORMA | contiene | ACTIVO | 1:N |
| ACTIVO | registra | OPERACION | 1:N |
| ACTIVO | registra | PRECIO | 1:N |

---

## 11. Diagrama entidad-relación

```mermaid
erDiagram
    USUARIO ||--o{ PLATAFORMA : "tiene"
    PLATAFORMA ||--o{ ACTIVO : "contiene"
    ACTIVO ||--o{ OPERACION : "registra"
    ACTIVO ||--o{ PRECIO : "registra"
```

---

## 12. Modelo relacional

```sql
CREATE TABLE usuario (
    id_usuario BIGSERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    nombre VARCHAR(150) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE plataforma (
    id_plataforma BIGSERIAL PRIMARY KEY,
    id_usuario BIGINT NOT NULL REFERENCES usuario(id_usuario) ON DELETE CASCADE,
    nombre VARCHAR(100) NOT NULL,
    tipo VARCHAR(20) NOT NULL,
    moneda_base VARCHAR(3) DEFAULT 'USD',
    activo BOOLEAN DEFAULT TRUE,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE activo (
    id_activo BIGSERIAL PRIMARY KEY,
    id_plataforma BIGINT NOT NULL REFERENCES plataforma(id_plataforma) ON DELETE CASCADE,
    simbolo VARCHAR(20) NOT NULL,
    nombre VARCHAR(200) NOT NULL,
    tipo VARCHAR(20) NOT NULL,
    moneda VARCHAR(3) DEFAULT 'USD',
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE operacion (
    id_operacion BIGSERIAL PRIMARY KEY,
    id_activo BIGINT NOT NULL REFERENCES activo(id_activo) ON DELETE CASCADE,
    tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('compra', 'venta')),
    fecha DATE NOT NULL,
    cantidad NUMERIC(18, 8) NOT NULL CHECK (cantidad > 0),
    precio_unitario NUMERIC(18, 8) NOT NULL CHECK (precio_unitario > 0),
    comision NUMERIC(18, 8) DEFAULT 0,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE precio (
    id_precio BIGSERIAL PRIMARY KEY,
    id_activo BIGINT NOT NULL REFERENCES activo(id_activo) ON DELETE CASCADE,
    fecha TIMESTAMP NOT NULL,
    precio NUMERIC(18, 8) NOT NULL CHECK (precio > 0),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_plataforma_usuario ON plataforma(id_usuario);
CREATE INDEX idx_activo_plataforma ON activo(id_plataforma);
CREATE INDEX idx_activo_simbolo ON activo(simbolo);
CREATE INDEX idx_operacion_activo ON operacion(id_activo);
CREATE INDEX idx_precio_activo_fecha ON precio(id_activo, fecha DESC);
```

---

## 13. Arquitectura

### 13.1 Diagrama de capas

```mermaid
flowchart TB
    FE["Frontend<br/>React + Vite<br/>Tailwind + Axios"]
    API["API REST<br/>FastAPI<br/>Routers + Schemas Pydantic"]
    SVC["Services<br/>Lógica de negocio<br/>Cálculos + validaciones"]
    DB["PostgreSQL<br/>SQLAlchemy ORM"]

    FE -->|HTTPS / JSON| API
    API --> SVC
    SVC -->|SQLAlchemy ORM| DB
```

---

### 13.2 Backend — estructura por dominios
```text
backend/
├── app/
│ ├── auth/ # JWT, login, dependencias de seguridad
│ ├── users/ # perfil de usuario
│ ├── platforms/ # CRUD plataformas
│ ├── assets/ # CRUD activos
│ ├── operations/ # CRUD operaciones
│ ├── prices/ # registro de precios
│ ├── portfolio/ # cálculos consolidados (dashboard, listado, vista por plataforma)
│ ├── core/ # config, database, seguridad
│ └── main.py
├── tests/
├── requirements.txt
└── .env
```

---

### 13.3 Frontend — estructura modular
```text
frontend/
├── src/
│ ├── api/ # Axios con interceptores
│ ├── auth/ # guards, sesión
│ ├── components/ # UI puro (Button, Input, Table, Card)
│ ├── pages/ # Login, Dashboard, Platforms, Assets, Operations, ConsolidatedList
│ ├── layouts/ # AuthLayout, DashboardLayout
│ ├── hooks/ # useAuth, usePlatforms, useAssets, useOperations, usePortfolio
│ ├── context/ # AuthContext
│ ├── services/ # lógica de negocio frontend
│ ├── routes/ # PrivateRoute, RoleRoute
│ ├── utils/ # validaciones, sanitización
│ └── main.jsx
└── package.json
```

---

### 13.4 Decisión: cálculos en el backend

Los cálculos financieros (capital invertido, valor actual, ganancia/pérdida, rendimiento) se implementan en la capa `portfolio/` del backend. El frontend solo consume los resultados. Razón: consistencia, testabilidad, no duplicar lógica.

---

### 13.5 Flujo completo

1. Usuario hace una acción en el frontend.
2. El frontend llama a la API REST con Axios (con JWT en el header).
3. FastAPI valida el token y los datos de entrada (Pydantic).
4. El servicio ejecuta la lógica de negocio y consulta la BD con SQLAlchemy.
5. El backend retorna la respuesta en JSON.
6. El frontend muestra el resultado.

---

## 14. Reglas de cálculo financiero

1. **Cantidad disponible** de un activo = suma de cantidades de compras − suma de cantidades de ventas.
2. **Precio promedio de compra** = suma(cantidad × precio_unitario de compras) / suma(cantidades de compras).
3. **Capital invertido actual** = cantidad_disponible × precio_promedio_compra.
4. **Precio actual** = último `PRECIO` registrado para ese activo (por fecha descendente). Si no hay, se usa el precio promedio de compra (o se marca "sin precio actual").
5. **Valor actual** = cantidad_disponible × precio_actual.
6. **Ganancia/pérdida** = valor_actual − capital_invertido_actual.
7. **Rendimiento %** = (ganancia/pérdida / capital_invertido_actual) × 100. Si capital_invertido_actual = 0, rendimiento = 0.

**Convención de comisiones (deseable):** la comisión de compra se suma al capital invertido; la comisión de venta se resta de la ganancia. Documentar la convención elegida.

**Moneda:** una sola moneda base (USD o COP) para el MVP. Sin conversión cambiaria.

---

## 15. Planificación por etapas

| Fase | Descripción | Entregable |
|---|---|---|
| Fase 1 — Diseño | Dominio, requisitos, modelo ER, modelo relacional, arquitectura. | Este documento |
| Fase 2 — Backend | API REST con FastAPI + PostgreSQL + JWT + cálculos. | Backend funcional + tests |
| Fase 3 — Frontend | Interfaz con React + Tailwind + Axios + rutas protegidas. | Frontend funcional |
| Fase 4 — Pruebas | pytest (unit + integration) + Vitest + Cypress. | Suite de tests |
| Fase 5 — Despliegue | Railway + Vercel + documentación + pitch. | URL viva + README |

---

## 16. Riesgos y mitigación

| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Cálculos financieros incorrectos | Alta | Alto | Tests unitarios de las fórmulas antes de implementar. Documentar reglas. Empezar con compras simples. |
| Tiempo insuficiente | Alta | Alto | MVP mínimo. Aplazar "deseables". Reutilizar código de módulos 9 y 10. |
| Bloqueo en frontend | Media | Alto | Reutilizar `task-manager-corporativo` del Módulo 8 como plantilla. |
| Bloqueo en JWT + roles | Media | Medio | El Módulo 7 tiene el código completo. Copiar y adaptar. |
| Despliegue falla | Media | Medio | Desplegar temprano (semana 2). No dejarlo para el final. |
| Tests no cubren lo crítico | Media | Medio | Testear fórmulas financieras y endpoints críticos. |
| Profesor rechaza el dominio | Baja | Alto | Enviar este documento antes de empezar. |
| Comisiones y fraccionadas complican el MVP | Media | Bajo | Posponerlas a "deseables". |
| Gráfico de evolución consume tiempo | Media | Bajo | Posponer a "deseable". |

---

## 17. Repositorio
```text
portfolio-tracker/
├── backend/
├── frontend/
├── database/
├── docs/
│ ├── planificacion.md
│ ├── README_FRONTEND.md
│ └── README_TEST.md
├── .gitignore
└── README.md
```