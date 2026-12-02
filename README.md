#Trick Love
implementación de archivos Git
Proyecto de videojuego desarrollado con integración de estructuras de datos y control de versiones en Git/GitHub.

## Enlaces del Proyecto
* **GDD (Game Design Document):** https://app.notion.com/p/GDD-parte-2-3e23624bceb3804ab9afef1104de5bf1?source=copy_link
* ## Información Técnica y Ejecución
* **Motor y Entorno:** Ren'Py (novela visual) y .NET / C# (aplicación de consola para lógica de estructuras).
* **Dependencias:** SDK de Ren'Py / .NET SDK instalado.
* **Instrucciones para ejecutar:**
  1. Clonar el repositorio: `git clone https://github.com/Erick016932/Proyecto-Equipo-Naranja.git`
  2. Para la novela visual: abrir la carpeta en el lanzador de Ren'Py y presionar **Launch Project**.
  3. Para el proyecto de consola en C#: entrar a `ProyectoEquipoNaranja` y ejecutar `dotnet run`.
* **Controles:** Clic izquierdo / Barra espaciadora para avanzar diálogos y seleccionar decisiones en los menús.
* **Errores conocidos:** [Ej. Ninguno detectado tras las pruebas finales / o anota si alguna imagen requiere ajuste].
* | Erick de Jesús Coxca Hernández | Desarrollo completo (Historia, Lógica y Git) | Matriz 2D, Listas (Simple, Doble, Circular, `List<T>`), Pila, Cola, Diccionario, Grafo y Árbol Binario | `ProyectoEquipoNaranja/Models/`, `ProyectoEquipoNaranja/Services/` y `script.rpy` |
* ## Evidencias de Pruebas y Correcciones
* **Prueba 1 (Flujo y variables en Ren'Py):** Se detectaron variables sin inicializar (`valentia_tony`, `confianza_coral`, `ruta_coral`) y un bloque `if/elif` desindentado en `script.rpy`. **Corrección:** Se declararon con `default` al inicio y se reestructuró el menú de decisiones.
* **Prueba 2 (Compilación y estructuras):** Verificación de ejecución en consola y validación con herramienta *Lint* de Ren'Py sin errores críticos.
## Estructura del Proyecto
* `ProyectoEquipoNaranja/Models/` — Modelos y estructuras de datos en C#.
* `ProyectoEquipoNaranja/Services/` — Lógica de operaciones y mecánicas del juego.
* `ProyectoEquipoNaranja/Program.cs` — Punto de entrada y menú de consola.
* `script.rpy` — Guion, variables, decisiones y finales de la novela visual.

## Créditos
* Desarrollo y documentación: Erick de Jesús Coxca Hernández.
* Recursos multimedia (fondos, personajes y pistas de audio): archivos locales del proyecto para fines académicos.
