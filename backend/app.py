import sys
import os

# Configuración de rutas para que Python encuentre los módulos
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS

# Importación de estructuras
from models.lista import Lista
from models.pila import Pila
from models.cola import Cola
from models.arbol_binario import ArbolBinario
from models.arbol_avl import ArbolAVL
from models.arbol_b import ArbolB
from models.tabla_hash import TablaHash
from models.grafo import Grafo
from models.arbol_general import ArbolGeneral

app = Flask(__name__, template_folder='../frontend/templates', static_folder='../frontend/static')
CORS(app)

# Instancias globales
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

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/<nombre_estructura>/<operacion>', methods=['GET', 'POST'])
def manejar_operacion(nombre_estructura, operacion):
    
    
    if nombre_estructura not in estructuras:
        return jsonify({"error": "Estructura no encontrada"}), 404
    
    modelo = estructuras[nombre_estructura]
    datos = request.get_json() if request.method == 'POST' else {}
    
    try:
        # ================= INSERTAR =================
        if operacion == 'insertar':
            valor = datos.get('valor')
            print(f"Valor recibido en backend: {valor}") 

            if not valor and nombre_estructura not in ['grafo']: 
                return jsonify({"error": "Valor requerido"}), 400

            elif nombre_estructura == 'hash':
                clave = datos.get('clave')
                valor_nombre = datos.get('valor')
                horario = datos.get('horario') 

                if not clave or not valor_nombre or not horario:
                    return jsonify({"error": "Ingresa Clave, Valor y Horario"}), 400

                conflicto = False
                curso_conflicto = None
                
                for bucket in modelo.tabla:
                    actual = bucket
                    while actual:
                        if hasattr(actual, 'horario') and actual.horario == horario:
                            conflicto = True
                            curso_conflicto = f"{actual.clave}: {actual.valor}"
                            break
                        actual = actual.siguiente
                    if conflicto:
                        break

                if conflicto:
                    return jsonify({
                        "error": f"❌ Conflicto de Horario: '{curso_conflicto}' ya está agendado a las {horario}"
                    }), 400

                modelo.insertar(clave, valor_nombre, horario)
            
            elif nombre_estructura == 'grafo':
                origen = datos.get('origen', valor)
                destino = datos.get('destino')
                if destino:
                    modelo.agregar_arista(origen, destino)
                else:
                    modelo.agregar_nodo(origen)
            
            elif nombre_estructura == 'arbol_general':
                padre = datos.get('padre')
                valor_nodo = datos.get('valor') 
                
                if padre:
                    # Agregar como hijo
                    if modelo.agregar_hijo(padre, valor_nodo):
                        return jsonify({
                            "mensaje": f"Agregado {valor_nodo} como hijo de {padre}",
                            "metricas": modelo.obtener_metricas()
                        }), 200
                    else:
                        return jsonify({"error": f"No se encontró el padre '{padre}'. Verifica que ya exista."}), 400
                else:
                    # Crear raíz
                    if modelo.insertar_raiz(valor_nodo):
                        return jsonify({
                            "mensaje": f"Raíz creada: {valor_nodo}", "metricas": modelo.obtener_metricas()}), 200
                    else:
                        return jsonify({"error": "Ya existe una raíz. Usa 'padre' para agregar hijos."}), 400
            
            elif nombre_estructura == 'pila':
                modelo.apilar(valor)
            
            elif nombre_estructura == 'cola':
                modelo.encolar(valor)
            
            else:
                # Lista, ArbolBinario, ArbolAVL, ArbolB
                modelo.insertar(valor)
            
            return jsonify({"mensaje": "Insertado exitosamente", "metricas": modelo.obtener_metricas()}), 200

        # ================= LIMPIAR =================
        elif operacion == 'limpiar' or operacion == 'clear':
            if nombre_estructura == 'arbol_binario':
                modelo.raiz = None
            elif nombre_estructura == 'arbol_avl':
                modelo.raiz = None
            elif nombre_estructura == 'arbol_b':
                # CORRECCIÓN 2: Reiniciar el árbol completo en lugar de acceder a NodoB
                estructuras[nombre_estructura] = ArbolB()
            elif nombre_estructura == 'lista':
                modelo.cabeza = None
                modelo.tamaño = 0
            elif nombre_estructura == 'pila':
                modelo.tope = None
                modelo.tamaño = 0
            elif nombre_estructura == 'cola':
                modelo.frente = None
                modelo.final = None
                modelo.tamaño = 0
            elif nombre_estructura == 'hash':
                modelo.tabla = [None] * modelo.capacidad
                modelo.tamaño = 0
            elif nombre_estructura == 'grafo':
                modelo.adj = {}
            elif nombre_estructura == 'arbol_general':
                modelo.raiz = None
            
            return jsonify({"mensaje": "Estructura limpiada"}), 200

        # ================= ELIMINAR =================
        elif operacion == 'eliminar':
            valor = datos.get('valor')
            
            if nombre_estructura == 'hash':
                res = modelo.eliminar(datos.get('clave', valor))
            elif nombre_estructura == 'pila':
                res = modelo.desapilar()
            elif nombre_estructura == 'cola':
                res = modelo.desencolar()
            else:
                res = modelo.eliminar(valor)
            
            return jsonify({"mensaje": "Operación completada", "resultado": res, "metricas": modelo.obtener_metricas()}), 200

        # ================= BUSCAR =================
        elif operacion == 'buscar':
            valor = datos.get('valor')
            
            if nombre_estructura == 'hash':
                res = modelo.buscar(datos.get('clave', valor))
            else:
                res = modelo.buscar(valor) if hasattr(modelo, 'buscar') else None
            
            return jsonify({"encontrado": res is not None, "resultado": res}), 200

               # ================= OBTENER (VISUALIZACIÓN) =================
        elif operacion == 'obtener':
            # Para Lista, Pila y Cola: 
            if nombre_estructura in ['lista', 'pila', 'cola']:
                return jsonify(modelo.obtener_todos()), 200
            
            # Para Tabla Hash:
            elif nombre_estructura == 'hash':
                buckets_data = []
                for i, bucket in enumerate(modelo.tabla):
                    items = []
                    current = bucket
                    while current:

                        items.append({
                            "clave": current.clave,
                            "valor": current.valor,
                            "horario": current.horario
                        })
                        current = current.siguiente
                    buckets_data.append({"indice": i, "cursos": items})
                return jsonify({"buckets": buckets_data}), 200
            
            # Para Árboles y Grafos: 
            else:
                return jsonify(modelo.obtener_estructura_grafica()), 200
        

        # ================= RECORRIDOS =================
        elif operacion == 'recorridos':
            resultado = {}
            
            if hasattr(modelo, 'preorden'):
                resultado['preorden'] = modelo.preorden()
            if hasattr(modelo, 'inorden'):
                resultado['inorden'] = modelo.inorden()
            if hasattr(modelo, 'postorden'):
                resultado['postorden'] = modelo.postorden()
            if hasattr(modelo, 'dfs'):
                nodos = modelo.obtener_todos() if hasattr(modelo, 'obtener_todos') else []
                resultado['dfs'] = modelo.dfs(nodos[0]) if nodos else []
            if hasattr(modelo, 'bfs'):
                nodos = modelo.obtener_todos() if hasattr(modelo, 'obtener_todos') else []
                resultado['bfs'] = modelo.bfs(nodos[0]) if nodos else []
            
            if not resultado:
                return jsonify({"error": "Recorridos no disponibles"}), 400
            
            return jsonify(resultado), 200
        
        # ================= MÉTRICAS =================
        elif operacion == 'metricas':
            return jsonify(modelo.obtener_metricas()), 200

        return jsonify({"error": "Operación no válida"}), 400

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Iniciando servidor en http://127.0.0.1:5000")
    app.run(debug=True, port=5000)