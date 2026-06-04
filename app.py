import os
import subprocess
import tempfile
from dotenv import load_dotenv
import gradio as gr
from openai import OpenAI

# Cargar variables de entorno
load_dotenv()

# --- Configuración de Cliente OpenRouter ---
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# --- Configuración de Modelos ---
MODELS = {
    "DeepSeek-V3 (Frontier)": "deepseek/deepseek-chat",
    "Qwen 2.5-Coder (Open Source)": "qwen/qwen-2.5-coder-32b-instruct",
    "GLM-4 (High Efficiency)": "zhipuai/glm-4-9b-chat"
}

# --- Lógica de Negocio ---

def translate_logic(source_code, source_lang, target_lang, model_choice):
    """Realiza la traducción de código entre lenguajes usando LLMs."""
    if not source_code.strip():
        return "⚠️ Por favor, ingresa el código fuente."
    
    model_id = MODELS.get(model_choice)
    
    prompt = f"""
    Eres un traductor de código experto. Traduce el siguiente segmento de código de {source_lang} a {target_lang}.
    
    --- CÓDIGO FUENTE ({source_lang}) ---
    {source_code}
    
    --- REQUISITOS ---
    1. Mantén la lógica intacta.
    2. Utiliza las mejores prácticas del lenguaje destino ({target_lang}).
    3. No incluyas explicaciones largas, solo el código traducido dentro de bloques Markdown.
    4. Asegúrate de que los nombres de variables sean coherentes.
    """

    try:
        response = client.chat.completions.create(
            model=model_id,
            messages=[
                {"role": "system", "content": "Analista Senior de Ingeniería de Software."},
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"❌ Error en la traducción: {str(e)}"

def performance_analysis(python_code, model_choice):
    """Traduce Python a C++ y simula la comparación de salida."""
    if not python_code.strip():
        return "⚠️ Por favor, ingresa el código Python.", "", ""
    
    model_id = MODELS.get(model_choice)
    
    # 1. Ejecutar Python localmente para obtener salida real
    python_output = ""
    try:
        with tempfile.NamedTemporaryFile(suffix=".py", delete=False, mode="w") as tmp:
            tmp.write(python_code)
            tmp_path = tmp.name
        
        result = subprocess.run(["python", tmp_path], capture_output=True, text=True, timeout=5)
        python_output = result.stdout if result.stdout else result.stderr
        os.remove(tmp_path)
    except Exception as e:
        python_output = f"Error al ejecutar Python: {str(e)}"

    # 2. Generar traducción a C++ y predecir salida
    prompt = f"""
    Traduce el siguiente código Python a C++ altamente optimizado.
    
    --- CÓDIGO PYTHON ---
    {python_code}
    
    --- REQUISITOS ---
    1. La lógica debe ser EXACTAMENTE la misma.
    2. Devuelve un bloque de código Markdown para el C++.
    3. Devuelve la SALIDA ESPERADA por consola en un bloque separado.
    4. Explica por qué el C++ es más eficiente en este caso específico.
    """
    
    try:
        response = client.chat.completions.create(
            model=model_id,
            messages=[
                {"role": "system", "content": "Experto en optimización C++ y Algoritmia."},
                {"role": "user", "content": prompt}
            ]
        )
        result_text = response.choices[0].message.content
        
        # Intentamos extraer el bloque de C++ y la explicación
        return result_text, python_output, "Misma salida (Simulada)"
    except Exception as e:
        return f"Error: {e}", python_output, ""

# --- Interfaz de Usuario (Gradio) ---

with gr.Blocks(theme=gr.themes.Default(primary_hue="orange", secondary_hue="slate"), title="CodeMorpher Pro") as demo:
    gr.HTML("""
        <div style='text-align: center; padding: 20px; background: linear-gradient(90deg, #1e3a8a 0%, #ea580c 100%); border-radius: 10px; margin-bottom: 20px;'>
            <h1 style='color: white; margin: 0; font-family: "Segoe UI", sans-serif;'>🚀 CodeMorpher Pro: Traductor & Optimizador</h1>
            <p style='color: #e5e7eb;'>Ingeniería de LLMs para Migración de Legado y Optimización de Rendimiento</p>
        </div>
    """)
    
    with gr.Tabs():
        # TAB 1: TRADUCTOR POLÍGLOTA
        with gr.Tab("🔄 Traductor Multi-Lenguaje"):
            with gr.Row():
                with gr.Column():
                    model_sel_1 = gr.Dropdown(choices=list(MODELS.keys()), value="DeepSeek-V3 (Frontier)", label="Motor de IA")
                    src_lang = gr.Dropdown(choices=["Python", "Go", "Java", "C++", "Javascript"], value="Python", label="Lenguaje Origen")
                    target_lang = gr.Dropdown(choices=["C++", "Go", "Python", "Rust", "Java"], value="C++", label="Lenguaje Destino")
                
                with gr.Column():
                    code_input = gr.Code(language="python", label="Código Fuente", lines=15)
                    translate_btn = gr.Button("Traducir Ahora ✨", variant="primary")
            
            code_output = gr.Markdown(label="Traducción Resultante")
            
            translate_btn.click(
                translate_logic, 
                inputs=[code_input, src_lang, target_lang, model_sel_1], 
                outputs=code_output
            )

        # TAB 2: COMPARATIVA DE RENDIMIENTO
        with gr.Tab("⚡ Análisis de Rendimiento (Py -> C++)"):
            gr.Markdown("### Convierta su lógica de negocio lenta a C++ nativo y compare los resultados.")
            
            with gr.Row():
                with gr.Column(scale=1):
                    model_sel_2 = gr.Dropdown(choices=list(MODELS.keys()), value="Qwen 2.5-Coder (Open Source)", label="Motor de Optimización")
                    python_input = gr.Code(language="python", value="def factorial(n):\n    if n == 0: return 1\n    return n * factorial(n-1)\n\nprint(factorial(10))", label="Código Python")
                    analyze_btn = gr.Button("Analizar & Optimizar 🚀", variant="primary")
                
                with gr.Column(scale=1):
                    comparison_output = gr.Markdown(label="Traducción C++ & Explicación")
            
            with gr.Row():
                with gr.Column():
                    py_exec_out = gr.Textbox(label="Salida Ejecución Python", interactive=False)
                with gr.Column():
                    cpp_exec_out = gr.Textbox(label="Salida Esperada C++", interactive=False, placeholder="La misma que Python (Pre-evaluada)")

            analyze_btn.click(
                performance_analysis,
                inputs=[python_input, model_sel_2],
                outputs=[comparison_output, py_exec_out, cpp_exec_out]
            )

    gr.Markdown("---")
    gr.HTML("<p style='text-align: center; color: #6b7280;'>Desarrollado por Faiber Andres Montes Gómez</p>")

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860, css="footer {visibility: hidden}")
