cat << 'EOF' > README.md
# TopicosBI-proyecto-mongodb

Proyecto del laboratorio de **Tópicos Especiales en Inteligencia de Negocios** sobre **MongoDB y MongoDB Atlas con Python (`pymongo`)**, control de versiones con Git/GitHub y automatización CI con Jenkins.

## Estructura del proyecto
- `notebook/`: scripts ejecutables (`connect.py`, y próximamente CRUD, índices y agregaciones).
- `notebooks/`: notebooks interactivos de exploración.
- `data/`: datos de muestra (`sample_data.json` en el siguiente paso).
- `.env.example`: plantilla de variables de entorno (nunca subir `.env`).
- `requirements.txt`: dependencias instaladas y validadas con Python 3.15.x.

## Configuración rápida
1. Crear y activar el entorno virtual en Git Bash:
   ```bash
   python -m venv myenv
   source myenv/Scripts/activate