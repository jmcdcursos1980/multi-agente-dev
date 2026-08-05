import os
import subprocess
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Cargar API Key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("❌ Error: No se encontró la GEMINI_API_KEY en el archivo .env")
    sys.exit(1)

client = genai.Client(api_key=API_KEY)
modelos = [
    "gemini-flash-latest",
    "gemini-2.5-flash",
    "gemini-1.5-flash",
    "gemini-2.0-flash",
    "gemini-pro-latest"
]

def consultar_gemini(prompt, system_instruction=""):
    config = types.GenerateContentConfig(
        temperature=0.2,
        system_instruction=system_instruction if system_instruction else None
    )
    
    respuesta = None
    for modelo in modelos:
        try:
            respuesta = client.models.generate_content(
                model=modelo,
                contents=prompt,
                config=config
            )
            break
        except Exception:
            continue
            
    if respuesta is None:
        raise Exception("Todos los modelos de Gemini fallaron al procesar la solicitud.")
        
    return respuesta.text

def limpiar_codigo(texto):
    texto = texto.strip()
    if "```python" in texto:
        texto = texto.split("```python")[1].split("```")[0].strip()
    elif "```" in texto:
        texto = texto.split("```")[1].split("```")[0].strip()
    return texto

# --- AGENTES ---

def agente_arquitecto(requerimiento):
    print("\n📐 [1/3] Agente Arquitecto: Diseñando especificaciones...")
    prompt = f"""
    Analiza el siguiente requerimiento o código a migrar/desarrollar:
    
    {requerimiento}
    
    Define:
    1. Estructura de funciones/clases requeridas.
    2. Casos de prueba esenciales que deben validarse.
    
    Sé conciso y claro en el diseño técnico.
    """
    system_instruction = "Eres un Arquitecto de Software experto. Diseñas arquitecturas limpias y defines especificaciones claras."
    return consultar_gemini(prompt, system_instruction)

def agente_desarrollador(especificaciones, requerimiento, feedback_error=None):
    print("\n💻 [2/3] Agente Desarrollador: Escribiendo código Python...")
    
    prompt = f"""
    REQUERIMIENTO INICIAL:
    {requerimiento}
    
    ESPECIFICACIONES DEL ARQUITECTO:
    {especificaciones}
    """
    
    if feedback_error:
        prompt += f"""
        ⚠️ ATENCIÓN: El código anterior falló al ejecutarse. Corrige los errores basándote en este reporte de Pytest:
        
        {feedback_error}
        """
        
    prompt += """
    REGLA IMPORTANTE: Si el requerimiento incluye interfaz gráfica (Tkinter/GUI), SEPARA totalmente la lógica de cálculo en funciones puras e independientes de la GUI. La ventana o ejecución de GUI debe ir protegida dentro del bloque `if __name__ == '__main__':` para que las pruebas unitarias puedan importar las funciones de cálculo sin abrir la ventana automáticamente.
    
    Devuelve UNICAMENTE el código Python funcional dentro de bloques de código. Sin explicaciones adicionales.
    """
    
    system_instruction = "Eres un Desarrollador Python Senior. Escribes código limpio, eficiente y bien estructurado."
    codigo_raw = consultar_gemini(prompt, system_instruction)
    return limpiar_codigo(codigo_raw)

def agente_qa(codigo, especificaciones):
    print("\n🧪 [3/3] Agente QA: Generando pruebas unitarias (pytest)...")
    prompt = f"""
    CÓDIGO A PROBAR:
    {codigo}
    
    ESPECIFICACIONES Y CASOS DE PRUEBA:
    {especificaciones}
    
    Escribe un archivo de pruebas usando 'pytest'.
    Importa UNICAMENTE las funciones de lógica de negocio desde el archivo 'codigo_generado.py' (NO pruebes elementos de interfaz gráfica o Tkinter).
    Asegúrate de cubrir los casos de prueba esenciales para las funciones de cálculo.
    
    Devuelve UNICAMENTE el código de las pruebas pytest. Sin explicaciones adicionales.
    """
    system_instruction = "Eres un Ingeniero de QA experto en Python y Pytest. Escribes pruebas rigurosas."
    tests_raw = consultar_gemini(prompt, system_instruction)
    return limpiar_codigo(tests_raw)

# --- EJECUTOR DE PRUEBAS ---

def ejecutar_pytest():
    try:
        resultado = subprocess.run(
            [sys.executable, "-m", "pytest", "test_codigo_generado.py", "-v"],
            capture_output=True,
            text=True
        )
        exito = resultado.returncode == 0
        salida = resultado.stdout + "\n" + resultado.stderr
        return exito, salida
    except Exception as e:
        return False, str(e)

# --- ORQUESTADOR PRINCIPAL ---

def flujo_multi_agente(requerimiento, max_intentos=3):
    # Paso 1: Arquitecto
    especificaciones = agente_arquitecto(requerimiento)
    
    feedback_error = None
    codigo = ""
    
    for intento in range(1, max_intentos + 1):
        print(f"\n🔄 --- Iteración {intento} de {max_intentos} ---")
        
        # Paso 2: Desarrollador
        codigo = agente_desarrollador(especificaciones, requerimiento, feedback_error)
        with open("codigo_generado.py", "w", encoding="utf-8") as f:
            f.write(codigo)
            
        # Paso 3: QA genera pruebas
        tests = agente_qa(codigo, especificaciones)
        with open("test_codigo_generado.py", "w", encoding="utf-8") as f:
            f.write(tests)
            
        # Ejecución real en consola
        print("⚙️ Ejecutando Pytest en el entorno real...")
        exito, salida_pytest = ejecutar_pytest()
        
        if exito:
            print("\n✅ ¡TODAS LAS PRUEBAS PASARON EXITOSAMENTE!")
            print("="*60)
            print(salida_pytest)
            print("="*60)
            return True, codigo
        else:
            print(f"\n❌ Se detectaron fallos en la iteración {intento}.")
            feedback_error = salida_pytest
            
    print("\n⚠️ Se alcanzó el número máximo de intentos sin lograr resolver todos los errores.")
    return False, codigo

if __name__ == "__main__":
    print("="*60)
    print("🤖 IA MULTI-AGENTE PARA DESARROLLO DE SOFTWARE")
    print("="*60)
    
    print("\nIngresa el requerimiento o pega el código a migrar.")
    print("Escribe 'FIN' en una línea nueva y presiona Enter para procesar:\n")
    
    lineas = []
    while True:
        linea = input()
        if linea.strip().upper() == "FIN":
            break
        lineas.append(linea)
        
    requerimiento = "\n".join(lineas).strip()
    
    if not requerimiento:
        print("❌ No ingresaste ningún requerimiento.")
    else:
        exito, codigo_final = flujo_multi_agente(requerimiento)
        if exito:
            print("\n🎉 Proceso finalizado con éxito.")
            print("Archivos creados: 'codigo_generado.py' y 'test_codigo_generado.py'")
        else:
            print("\n❌ El proceso terminó con advertencias o errores pendientes.")