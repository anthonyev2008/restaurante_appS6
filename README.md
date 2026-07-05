# Sistema de Gestión de Restaurante — Tarea Semana 6
## Programación Orientada a Objetos
---
## Nombre: Anthony Jorlayn Espin Vintimilla
---

## Descripción del sistema

Este proyecto evoluciona el sistema `restaurante_app` de la Semana 5 aplicando los
principios fundamentales de la Programación Orientada a Objetos: **herencia**,
**encapsulación** y **polimorfismo**. El sistema se centra en los productos del
menú de un restaurante y organiza las clases mediante una jerarquía: una clase
padre general (`Producto`) y dos clases hijas especializadas (`Platillo` y
`Bebida`). Una clase de servicio (`Restaurante`) administra la lista de
productos registrados y muestra su información en consola.

---

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py      # Inicializa el paquete de modelos
│   ├── producto.py       # Clase padre Producto
│   ├── platillo.py       # Clase hija Platillo (hereda de Producto)
│   └── bebida.py         # Clase hija Bebida (hereda de Producto)
├── servicios/
│   ├── __init__.py       # Inicializa el paquete de servicios
│   └── restaurante.py    # Clase Restaurante (servicio principal)
└── main.py                # Punto de arranque del programa
```

---

## Relación de herencia aplicada

`Producto` es la clase padre y agrupa los atributos comunes a cualquier
producto del menú: `nombre`, `precio` (encapsulado) y `disponible`.

`Platillo` y `Bebida` son clases hijas que **heredan** de `Producto` mediante
`super().__init__()`, reutilizando así los atributos del padre sin
duplicar código, y agregan sus propios atributos específicos:

- **Platillo** agrega `tipo_platillo` y `tiempo_preparacion`.
- **Bebida** agrega `volumen_ml` y `tipo_bebida`.

```
Producto
├── Platillo   (+ tipo_platillo, tiempo_preparacion)
└── Bebida     (+ volumen_ml, tipo_bebida)
```

---

## Atributo encapsulado

El atributo `__precio` de la clase `Producto` está encapsulado (doble guion
bajo). No puede leerse ni modificarse directamente desde fuera de la clase;
solo se accede a través de:

- `obtener_precio()`: devuelve el valor actual del precio.
- `cambiar_precio(nuevo_precio)`: valida que el nuevo precio sea mayor a cero
  antes de asignarlo. Si no lo es, lanza un `ValueError`, evitando que el
  precio del producto quede en un estado inválido (negativo o en cero).

---

## Método usado para demostrar polimorfismo

El método `mostrar_informacion()` se define en `Producto` y se **sobrescribe**
en `Platillo` y en `Bebida`, cada una mostrando sus propios atributos.

La clase `Restaurante`, en su método `mostrar_productos()`, recorre la lista
de productos (que contiene una mezcla de objetos `Platillo` y `Bebida`) y
llama a `producto.mostrar_informacion()` sobre cada uno. Aunque la línea de
código es la misma para todos los objetos, cada uno ejecuta su propia versión
del método según su tipo real — esto es polimorfismo.

---

## Cómo ejecutar el programa

```bash
cd restaurante_app
python main.py
```

---

## Reflexión

Aplicar herencia, encapsulación y polimorfismo en un proyecto modular no es
solo un requisito académico: refleja cómo se organiza el software en
proyectos reales. La herencia evitó repetir el código de `nombre`, `precio`
y `disponible` en `Platillo` y en `Bebida`, permitiendo extender `Producto`
sin duplicarlo. La encapsulación del precio protegió al sistema de valores
inválidos que podrían romper la lógica del negocio (por ejemplo, cobrar cero
o un valor negativo). Y el polimorfismo permitió que `Restaurante` trabajara
con una sola lista de productos mixta, sin necesidad de preguntar
constantemente "¿esto es un platillo o una bebida?" antes de mostrar su
información. En conjunto, estos tres principios hacen que el proyecto sea
más fácil de mantener y de escalar si en el futuro se agregan nuevos tipos
de producto, como por ejemplo `Postre` o `Combo`.
