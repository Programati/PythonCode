# 🧠 Guía práctica: ¿Cuándo usar clases abstractas en Python?

Pensar en clases abstractas antes de programar te posiciona como arquitecto de software. Esta guía te ayuda a detectar cuándo implementarlas y qué problemas resuelven.

---

## ✅ ¿Qué problemas resuelve una clase abstracta?

- **Define una interfaz común** para objetos con comportamientos distintos.
- **Evita duplicación de código** en estructuras similares.
- **Facilita mantenimiento y escalabilidad** del sistema.
- **Permite polimorfismo**: tratar distintos objetos de forma uniforme.
- **Separa el “qué hace” del “cómo lo hace”**.

---

## 🧭 Preguntas clave para detectar si necesitás una clase abstracta

### 1. ¿Tengo varias clases con métodos iguales pero lógica distinta?
Ejemplo: `calcular_precio()` en productos físicos vs digitales.

➡️ **Sí** → Candidato claro para clase abstracta.

---

### 2. ¿Quiero que distintas clases se comporten igual desde afuera?
Ejemplo: `JugadorHumano` y `JugadorBot` deben responder a `jugar_carta()`.

➡️ **Sí** → Necesitás una interfaz común.

---

### 3. ¿Estoy diseñando algo que puede tener variantes en el futuro?
Ejemplo: hoy `ExportadorCSV`, mañana `ExportadorPDF`.

➡️ **Sí** → Usá clase abstracta desde el inicio para escalar sin romper.

---

### 4. ¿Quiero forzar que todas las subclases implementen ciertos métodos?
Ejemplo: `procesar_pago()` debe existir sí o sí.

➡️ **Sí** → Usá clase abstracta para evitar errores por omisión.

---

### 5. ¿Estoy modelando un concepto general que no se instancia directamente?
Ejemplo: `Animal` no se instancia, pero `Perro` y `Gato` sí.

➡️ **Sí** → Es una clase abstracta.

---

## 🔍 Ejemplos aplicables a tus sistemas

### 🃏 Torneo de truco
- Clase abstracta: `JugadorBase`
- Subclases: `JugadorHumano`, `JugadorBot`, `JugadorRemoto`
- Método común: `jugar_carta()`

---

### 🛒 Sistema de ventas
- Clase abstracta: `ProductoBase`
- Subclases: `ProductoUnitario`, `ProductoPorPeso`, `ProductoDigital`
- Método común: `calcular_precio()`

---

### 🌐 Página web
- Clase abstracta: `FormularioBase`
- Subclases: `FormularioContacto`, `FormularioRegistro`
- Método común: `validar_campos()`

---

## 🛠️ Tip práctico para tu flujo de trabajo

1. ✏️ Listá las clases que vas a tener.  
2. 🔍 Buscá métodos con nombres repetidos.  
3. 🧩 Agrupá esos métodos en una clase abstracta.  
4. 🧪 Pensá si esa clase tiene sentido por sí sola. Si no, ¡es abstracta!

---