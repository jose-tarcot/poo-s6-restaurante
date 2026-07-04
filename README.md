# Pizzería Tarco – Taller Semana 6 (Programación Orientada a Objetos)

- Estudiante: José Alberto Tarco Tipán
- Materia: Programación Orientada a Objetos
- Tema de la entrega: organización modular de un sistema orientado a objetos en Python

## Descripción del sistema

Este proyecto implementa una versión mejorada del sistema `restaurante_app` para
**Pizzería Tarco**, una pizzería y restaurante de comida italiana, aplicando los principios fundamentales de la
Programación Orientada a Objetos: **herencia**, **encapsulación** y **polimorfismo**. El
sistema representa los productos disponibles mediante una clase padre `Producto` y dos
clases hijas especializadas, `Platillo` y `Bebida`. Un servicio `Restaurante` administra la
lista de productos registrados y permite mostrar el menú completo en consola.

El programa crea dos platillos y dos bebidas propios de este restaurante, los registra y
muestra su información utilizando el mismo método (`mostrar_informacion()`), evidenciando
cómo cada tipo de objeto responde de forma distinta a la misma llamada.

## Estructura del proyecto

```
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py      # Clase padre Producto
│   ├── platillo.py       # Clase hija Platillo
│   └── bebida.py         # Clase hija Bebida
├── servicios/
│   ├── __init__.py
│   └── restaurante.py    # Clase de servicio Restaurante
└── main.py                # Punto de arranque del programa
```

- **`modelos/producto.py`**: define la clase `Producto`, con los atributos comunes a
  cualquier producto del restaurante: `nombre`, `__precio` (encapsulado) y `disponible`.
- **`modelos/platillo.py`**: define la clase `Platillo`, que hereda de `Producto` y agrega
  los atributos propios `tipo_platillo` (tipo de platillo) y `calorias` (calorías).
- **`modelos/bebida.py`**: define la clase `Bebida`, que hereda de `Producto` y agrega los
  atributos propios `volumen_ml` (volumen (ml)) y `tipo_bebida` (tipo de bebida).
- **`servicios/restaurante.py`**: define la clase `Restaurante`, encargada de almacenar los
  productos en una lista y mostrar el menú completo.
- **`main.py`**: crea los objetos, los registra en el restaurante y muestra los resultados
  en consola.

## Relación de herencia aplicada

Se aplicó una relación de herencia simple entre una clase general y dos clases
especializadas:

```
Producto
├── Platillo
└── Bebida
```

`Platillo` y `Bebida` heredan de `Producto` los atributos `nombre`, `__precio` y
`disponible`, reutilizándolos mediante `super().__init__()` en sus respectivos
constructores, y cada una agrega únicamente los atributos que le son propios, razonando qué
información pertenece a la clase padre y cuál es exclusiva de cada clase hija.

## Atributo encapsulado

El atributo `__precio` de la clase `Producto` está encapsulado (nombre con doble guion
bajo). No se accede ni se modifica directamente desde fuera de la clase; en su lugar se
utilizan los métodos:

- `obtener_precio()`: devuelve el valor actual del precio.
- `cambiar_precio(nuevo_precio)`: valida que el nuevo precio sea mayor a cero antes de
  asignarlo; si no lo es, rechaza el cambio y muestra un mensaje de error.

## Método utilizado para demostrar polimorfismo

El método `mostrar_informacion()`, definido inicialmente en `Producto`, es sobrescrito en
`Platillo` y en `Bebida` para mostrar información específica de cada tipo de producto. En
`servicios/restaurante.py`, el método `mostrar_menu()` recorre la lista de productos
registrados y llama a `producto.mostrar_informacion()` sobre cada uno; aunque la llamada es
la misma para todos los objetos, cada uno ejecuta su propia versión del método según su
clase real (Platillo o Bebida), lo que evidencia el polimorfismo.

## Reflexión

Desarrollar este sistema para una pizzería me ayudó a entender que la clase padre Producto debe contener solo lo que cualquier producto necesita, dejando que cada clase hija decida qué información adicional le da sentido, como el tipo de platillo y las calorías en una pizza, o el tipo de bebida en una gaseosa o un té. La encapsulación del precio evita cambios accidentales o inválidos, y el polimorfismo permitió que el restaurante mostrara todo el menú sin necesidad de distinguir manualmente entre platillos y bebidas al momento de imprimir la información.

## Ejecución del programa

Desde la carpeta raíz del proyecto:

```bash
cd restaurante_app
python3 main.py
```
