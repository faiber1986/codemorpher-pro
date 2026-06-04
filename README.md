# 🔄 CodeMorpher Pro: Traducción & Análisis de Rendimiento

![Code Translator Banner](./assets/banner.png)

## 📌 Introducción
Como experto en arquitectura de software y LLM Engineering, presento **CodeMorpher Pro**, una solución de grado empresarial diseñada para la migración de sistemas legados y la optimización de algoritmos mediante la traducción de código políglota.

El núcleo de este proyecto es la **transpilación inteligente** de Python a C++, permitiendo a los desarrolladores identificar cuellos de botella y generar equivalentes nativos de alto rendimiento sin perder la coherencia funcional.

---

## 🧠 Arquitectura de Inteligencia Artificial

Para este proyecto, hemos orquestado los modelos de lenguaje más avanzados del mercado actual, accesibles a través de **OpenRouter**:

1.  **DeepSeek-V3 (Modelo Fronterizo)**: Utilizado para la comprensión semántica profunda de lógicas arquitectónicas complejas.
2.  **Qwen 2.5-Coder-32B (Modelo de Código Abierto)**: Especializado en la generación de sintaxis precisa y optimización de algoritmos de bajo nivel.
3.  **GLM-4 (Eficiencia Extrema)**: Alternativa de alto rendimiento para traducciones rápidas y precisas.

---

## ✨ Características Principales

### 🔄 1. Traductor Multi-Lenguaje (Tab 1)
Permite la migración bidireccional entre **Python, Go, Java, C++ y Javascript**. El sistema no solo traduce la sintaxis, sino que adapta los modismos (idioms) de cada lenguaje para garantizar un código idiomático y mantenible.

### ⚡ 2. Análisis de Rendimiento Python -> C++ (Tab 2)
Esta funcionalidad única permite:
-   **Ejecución Nativa**: El sistema ejecuta el código Python localmente para capturar la salida real (`stdout`).
-   **Optimización C++**: Genera una versión en C++ alineada con los estándares modernos (C++17/20).
-   **Validación Cruzada**: Muestra la salida de Python y la salida esperada en C++ lado a lado para asegurar que el comportamiento es idéntico.

---

## 🛠️ Stack Tecnológico

| Componente | Tecnología |
| :--- | :--- |
| **Frontend** | Gradio (Orange & Slate Theme) |
| **Orquestador** | OpenRouter API / OpenAI SDK |
| **Modelos** | DeepSeek-V3, Qwen 2.5, GLM-4 |
| **Ejecución** | Python Subprocess Engine |

---

## 🚀 Instalación y Uso

### Configuración del Entorno
Asegúrese de tener configuradas sus variables de entorno en el archivo `.env`:
```env
OPENROUTER_API_KEY=tu_clave_aqui
```

### Ejecución de la Aplicación
1. Instale las dependencias necesarias:
   ```bash
   pip install -r requirements.txt
   ```
2. Inicie el servidor:
   ```bash
   python app.py
   ```

## 🐳 Ejecución con Docker (Recomendado)

### Build
```bash
docker build -t codemorpher-pro .
```

### Run
```bash
docker run -p 7860:7860 --env-file .env codemorpher-pro
```

Luego abre http://localhost:7860 en tu navegador.

---

## 📝 Guía de Uso Profesional

### Ejemplo de Traducción (Python a Go)
1. Inserte un script de Python (ej: procesador de logs).
2. Seleccione **Go** como lenguaje destino.
3. El sistema generará una estructura de `structs` y `methods` óptima en Go.

### Ejemplo de Optimización (Fuerza Bruta a C++)
1. Pegue un algoritmo de cálculo matemático pesado en la segunda pestaña.
2. Haga clic en **Analizar & Optimizar**.
3. Observe cómo el sistema reemplaza los ciclos de Python por implementaciones de C++ eficientes, explicando las ganancias de memoria y tiempo de ejecución.

---
*Documentación desarrollada por el equipo de Expertos en LLM Engineering.*
