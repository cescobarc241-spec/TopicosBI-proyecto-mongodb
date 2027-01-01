# 🗂️ TopicosBI — Proyecto MongoDB (`TopicosBI-proyecto-mongodb`)

Proyecto para trabajar MongoDB (local y Atlas) desde Python con `pymongo`, control de versiones en Git/GitHub y evidencias de automatización CI en Jenkins, sobre la base de datos `biblioteca27` (`libros` y `editores`).

- 🎓 **Curso:** Tópicos Especiales en Inteligencia de Negocios
- 🗄️ **Base de datos:** `biblioteca27` (`libros`, `editores`)
- 🛠️ **Stack:** Python (`pymongo`, `python-dotenv`, `pandas`, `jupyterlab`, `pytest`), Git, Jenkins

---

## 📁 Estructura del Proyecto

```text
TopicosBI-proyecto-mongodb/
├── data/
│   └── sample_data.json              # Lote de ejemplo de editores y libros
├── Evidencia/                        # Capturas de ejecución de los notebooks
├── Jenkins_Evi/                      # Capturas de evidencia del CI en Jenkins
├── myenv/                            # Entorno virtual local (no se sube a Git)
├── notebook/                         # Notebooks ejecutables en orden (Lab 6)
│   ├── 1_connect.ipynb               # Conexión a MongoDB vía .env
│   ├── 2_inserts.ipynb               # Inserción de documentos
│   ├── 3_reads.ipynb                 # Consultas básicas
│   ├── 4_updates.ipynb               # Actualizaciones y reemplazos
│   ├── 5_deletes.ipynb               # Eliminación controlada
│   ├── 6_advanced_queries.ipynb      # Operadores lógicos, arrays, subdocumentos y $regex
│   ├── 7_sort_pagination_count.ipynb # Ordenamiento, skip, limit y conteo
│   ├── 8_indexes_and_perf.ipynb      # Índices y análisis de rendimiento (explain)
│   └── 9_aggregation_examples.ipynb  # Pipelines ($group, $unwind, $lookup)
├── notebooks/                        # Exploración interactiva
│   └── tutorial_mongodb.ipynb        # Guía práctica con pandas
├── .env                              # Credenciales locales (ignorado por Git)
├── .env.example                      # Plantilla de variables de entorno
├── .gitignore                        # Reglas de exclusión de Git
├── Jenkinsfile                       # Pipeline declarativo de CI (Windows / bat)
├── README.md                         # Documentación del proyecto
└── requirements.txt                  # Dependencias de Python
```

---

## 🧩 Para qué sirve cada carpeta y archivo clave

- `data/sample_data.json`: guarda documentos de prueba de `editores` y `libros` para reproducir el esquema sin depender de cargas manuales.
- `notebook/`: contiene los pasos formales del laboratorio separados por tema para ejecutarlos y revisarlos uno a uno.
- `notebooks/`: agrupa la exploración interactiva en `tutorial_mongodb.ipynb` combinando consultas con `pandas`.
- `Evidencia/`: almacena las capturas que respaldan la ejecución de cada notebook.
- `Jenkins_Evi/`: almacena las capturas (`Jenkins01.png` a `Jenkins08.png`) que respaldan la ejecución del flujo en Jenkins.
- `Jenkinsfile`: define el pipeline declarativo de Integración Continua (`Checkout`, `Install`, `Verify`) adaptado para agente Windows.
- `.env` y `.env.example`: separan la configuración real (`MONGODB_URI`, `MONGODB_URI_ATLAS`, `MONGODB_NAME`) de la plantilla pública para no exponer secretos en el repositorio.
- `requirements.txt`: define el paquete mínimo necesario para levantar el entorno en otra máquina.

---

## ⚡ Inicio rápido

1. **Crear el entorno virtual**
   ```bash
   py -3.15 -m venv myenv
   ```

2. **Activar el entorno virtual**
   - Windows (PowerShell / CMD):
     ```bash
     myenv\Scripts\activate
     ```
   - Git Bash / Linux / macOS:
     ```bash
     source myenv/Scripts/activate
     ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurar variables de entorno**
   Copia `.env.example` a `.env` y completa tus credenciales:
   ```bash
   cp .env.example .env
   ```
   ```env
   MONGO_TARGET=local
   MONGODB_URI=mongodb://localhost:27017
   MONGODB_URI_ATLAS=mongodb+srv://<usuario>:<db_password>@cluster0.<xxxxxxx>.mongodb.net/?retryWrites=true&w=majority
   MONGODB_NAME=biblioteca27
   ```

5. **Cargar datos y ejecutar notebooks**
   - **Carga inicial:** ejecuta `notebook/2_inserts.ipynb` (o `python notebook/inserts.py` si utilizas el script `.py`).
   - **Recorrido del laboratorio:** corre en orden `notebook/1_connect.ipynb` hasta `notebook/9_aggregation_examples.ipynb` usando el kernel `myenv (Python 3.15.2)`.
   - **Exploración visual:** ejecuta celda por celda `notebooks/tutorial_mongodb.ipynb`.

---

## 👤 Autor

**Cristian Alexander Escobar Campos** 
