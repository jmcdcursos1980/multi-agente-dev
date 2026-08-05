AI Multi-Agent Software Development Framework

Este proyecto implementa una arquitectura colaborativa de múltiples agentes de Inteligencia Artificial (Gemini API) orientada al desarrollo, migración y refactorización autónoma de software en Python. El sistema integra un bucle de auto-corrección en tiempo real (Self-Healing) mediante la ejecución de pruebas unitarias reales con pytest.

📐 Arquitectura de la Solución

El pipeline coordina tres agentes con responsabilidades delimitadas y una fase de validación ejecutada directamente en el sistema operativo:

┌───────────────────────────────┐
               │    Requerimiento / Código     │
               └───────────────┬───────────────┘
                               │
                               ▼
               ┌───────────────────────────────┐
               │    [1] Agente Arquitecto       │ ──► Diseña la estructura técnica
               └───────────────┬───────────────┘     y los casos de prueba.
                               │
                               ▼
               ┌───────────────────────────────┐
               │   [2] Agente Desarrollador    │ ──► Escribe el módulo de
               └───────────────┬───────────────┘     código en Python.
                               │
                               ▼
               ┌───────────────────────────────┐
               │       [3] Agente QA           │ ──► Genera la suite de
               └───────────────┬───────────────┘     pruebas en Pytest.
                               │
                               ▼
 ┌──────────────────────────────────────────────────────────┐
 │           Ejecución de Pytest en Consola Real            │
 └─────────────┬───────────────────────────────┬────────────┘
               │                               │
       [❌ Pruebas Fallidas]           [✅ Pruebas Aprobadas]
               │                               │
               ▼                               ▼
 ┌───────────────────────────┐   ┌───────────────────────────┐
 │ Envia traceback exacto al │   │  Entrega final de código  │
 │ Desarrollador (Bucle)     │   │  y pruebas validadas      │
 └───────────────────────────┘   └───────────────────────────┘

Agente Arquitecto: Analiza la solicitud (sea desarrollo desde cero o migración legacy) y define las especificaciones técnicas y casos borde.

Agente Desarrollador: Escribe el código Python limpio, separando la lógica de negocio de la interfaz.

Agente QA: Construye la suite de pruebas unitarias basadas en pytest.

Bucle de Auto-Corrección (Self-Healing): Ejecuta pytest mediante un subproceso real. Si la consola arroja errores, el traceback exacto se reinyecta al Desarrollador para corregir la función de forma autónoma.

Alcance y Capacidades
Este framework no está limitado a un único tipo de tarea; es un entorno de desarrollo general diseñado para:

Desarrollo de Software General desde Cero: Creación de algoritmos, estructuras de datos, procesadores y utilidades a partir de requerimientos en lenguaje natural.

Modernización de Sistemas Legacy: Migración y traducción de lógica de negocio antigua (COBOL, Clipper, C, Fortran) a código Python moderno orientado a objetos.

Refactorización y Deuda Técnica: Reestructuración de módulos complejos bajo buenas prácticas de programación sin romper las funcionalidades existentes.

Validación Autónoma de Calidad: Garantía de funcionamiento antes de entrega mediante pruebas unitarias aprobadas al 100%.

Estructura del Repositorio

mp-11-multi-agente-dev/
├── .env                  # Variables de entorno (API Key de Google Gemini)
├── .env.ejemplo          # Plantilla para la configuración de entorno
├── .gitignore            # Exclusión de entornos virtuales y temporales
├── README.md             # Documentación del proyecto
├── requirements.txt      # Dependencias del proyecto
├── app.py                # Orquestador principal y lógica multi-agente
├── codigo_generado.py    # Módulo Python resultante (generado dinámicamente)
└── test_codigo_generado.py # Pruebas unitarias pytest (generadas dinámicamente)

Requisitos Previos
Python: 3.10 o superior.

API Key de Google Gemini: Configurada en el archivo .env.

Instalación de dependencias

pip install -r requirements.txt

Guía de Ejecución Rápida
Configura tu API Key en el archivo .env:

python app.py

Ingresa tu requerimiento o código a migrar en la consola, escribe FIN en una nueva línea y presiona Enter.

============================================================
🤖 IA MULTI-AGENTE PARA DESARROLLO DE SOFTWARE
============================================================

📐 [1/3] Agente Arquitecto: Diseñando especificaciones...
💻 [2/3] Agente Desarrollador: Escribiendo código Python...
🧪 [3/3] Agente QA: Generando pruebas unitarias (pytest)...

🔄 --- Iteración 1 de 3 ---
⚙️ Ejecutando Pytest en el entorno real...

✅ ¡TODAS LAS PRUEBAS PASARON EXITOSAMENTE!
============================================================
test_codigo_generado.py::test_calculo_promedio PASSED       [ 50%]
test_codigo_generado.py::test_lista_vacia PASSED            [100%]
============================================================

🎉 Proceso finalizado con éxito.
Archivos creados: 'codigo_generado.py' y 'test_codigo_generado.py'

Proceso finalizado con éxito.
Archivos creados: 'codigo_generado.py' y 'test_codigo_generado.py'

Licencia
MIT

👤 Autor
jmcdcursos
Jose Maestre