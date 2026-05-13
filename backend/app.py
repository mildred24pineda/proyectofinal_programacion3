import sys
import os
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)


from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
from models.lista import Lista
from models.pila import Pila
from models.cola import Cola
from models.arbol_binario import ArbolBinario
from models.arbol_avl import ArbolAVL
from models.arbol_b import ArbolB
from models.tabla_hash import TablaHash
from models.grafo import Grafo
from models.arbol_general import ArbolGeneral

# 3. CONFIGURACIÓN DE LA APP
app = Flask(
    __name__,
    template_folder='../frontend/templates',
    static_folder='../frontend/static'
)

# Habilitar CORS para permitir comunicación con el frontend
CORS(app)

# 4. INSTANCIAS GLOBALES DE LAS ESTRUCTURAS
# Mantenemos el estado de las estructuras en memoria mientras el servidor corre
estructuras = {
    "lista": Lista(),
    "pila": Pila(),
    "cola": Cola(),
    "arbol_binario": ArbolBinario(),
    "arbol_avl": ArbolAVL(),
    "arbol_b": ArbolB(),
    "hash": TablaHash(),
    "grafo": Grafo(),
    "arbol_general": ArbolGeneral()
}

# 5. RUTAS DEL SERVIDOR

# Ruta principal: sirve la interfaz
@app.route('/')
def index():
    return render_template('index.html')

# Ruta dinámica para operaciones sobre las estructuras
# URL formato: /api/<nombre_estructura>/<operacion>
@app.route('/api/<nombre_estructura>/<operacion>', methods=['GET', 'POST'])
def manejar_operacion(nombre_estructura, operacion):
    
    # Verificar si la estructura solicitada existe
    if nombre_estructura not in estructuras:
        return jsonify({"error": "Estructura no encontrada"}), 404
    
    modelo = estructuras[nombre_estructura]
    datos = request.get_json() if request.method == 'POST' else {}
    
    try:
        # --- OPERACIÓN: INSERTAR ---
        if operacion == 'insertar':
            valor = datos.get('valor')
            
            if nombre_estructura == 'hash':
                clave = datos.get('clave')
                if clave and valor is not None:
                    modelo.insertar(clave, valor)
                else:
                    return jsonify({"error": "Clave y valor requeridos para Hash"}), 400
            
            elif nombre_estructura == 'grafo':
                origen = datos.get('origen')
                destino = datos.get('destino')
                nodo = datos.get('nodo')
                if origen and destino:
                    modelo.agregar_arista(origen, destino)
                elif nodo:
                    modelo.agregar_nodo(nodo)
            
            elif nombre_estructura == 'arbol_general':
                padre = datos.get('padre')
                hijo = valor
                if padre is not None and hijo is not None:
                    modelo.agregar_hijo(padre, hijo)
                elif hijo is not None:
                    modelo.insertar_raiz(hijo)
            
            elif nombre_estructura == 'pila':
                modelo.apilar(valor)
            
            elif nombre_estructura == 'cola':
                modelo.encolar(valor)
            
            else:
                # Lista, Árboles Binarios, AVL, B
                modelo.insertar(valor)
            
            return jsonify({"mensaje": "Insertado exitosamente", "metricas": modelo.obtener_metricas()}), 200

        # --- OPERACIÓN: ELIMINAR ---
        elif operacion == 'eliminar':
            valor = datos.get('valor')
            
            if nombre_estructura == 'hash':
                clave = datos.get('clave')
                eliminado = modelo.eliminar(clave)
                return jsonify({"mensaje": "Operación completada", "eliminado": eliminado, "metricas": modelo.obtener_metricas()}), 200
            
            elif nombre_estructura == 'pila':
                resultado = modelo.desapilar()
                return jsonify({"mensaje": "Desapilado", "resultado": resultado, "metricas": modelo.obtener_metricas()}), 200
            
            elif nombre_estructura == 'cola':
                resultado = modelo.desencolar()
                return jsonify({"mensaje": "Desencolado", "resultado": resultado, "metricas": modelo.obtener_metricas()}), 200
            
            elif nombre_estructura == 'arbol_general':
                # La eliminación en árbol general es compleja, se simplifica o se puede ignorar en esta demo básica
                return jsonify({"mensaje": "Eliminación en Arbol General no implementada en esta versión simple"}), 200

            else:
                eliminado = modelo.eliminar(valor)
                return jsonify({"mensaje": "Operación completada", "eliminado": eliminado, "metricas": modelo.obtener_metricas()}), 200

        # --- OPERACIÓN: BUSCAR ---
        elif operacion == 'buscar':
            valor = datos.get('valor')
            clave = datos.get('clave')
            
            resultado = None
            
            if nombre_estructura == 'hash':
                resultado = modelo.buscar(clave)
            elif nombre_estructura in ['arbol_general', 'grafo']:
                # Búsqueda específica para grafos/árboles generales puede requerir lógica adicional
                # Por ahora devolvemos existencia
                resultado = True if valor else False 
            elif nombre_estructura == 'arbol_b':
                 resultado = modelo.buscar(valor)
            else:
                resultado = modelo.buscar(valor)
            
            return jsonify({"encontrado": resultado is not None, "resultado": resultado}), 200

        # --- OPERACIÓN: OBTENER DATOS (Visualización) ---
        elif operacion == 'obtener':
            if nombre_estructura == 'arbol_b':
                return jsonify(modelo.obtener_json()), 200
            elif nombre_estructura == 'grafo':
                return jsonify(modelo.obtener_todos()), 200
            elif nombre_estructura == 'arbol_general':
                return jsonify(modelo.obtener_todos()), 200
            else:
                return jsonify(modelo.obtener_todos()), 200

        # --- OPERACIÓN: RECORRIDOS (Árbol Binario) ---
        elif operacion == 'recorridos':
            if nombre_estructura == 'arbol_binario':
                return jsonify({
                    "preorden": modelo.preorden(),
                    "inorden": modelo.inorden(),
                    "postorden": modelo.postorden()
                }), 200
            return jsonify({"error": "No aplicable"}), 400

        # --- OPERACIÓN: MÉTRICAS ---
        elif operacion == 'metricas':
            return jsonify(modelo.obtener_metricas()), 200

        return jsonify({"error": "Operación no reconocida"}), 400

    except Exception as e:
        # Retornar error del servidor con el detalle
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)