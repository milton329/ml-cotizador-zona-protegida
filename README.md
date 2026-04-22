# Cotizador Automático — Zona Protegida · GrupoSSI

> **Autores:** Milton Jaramillo & Jhanluy Bolívar  
> **Programa:** Especialización en Aprendizaje Automático  
> **Empresa:** GrupoSSI — Sector Salud, Colombia

---

## Descripción del Problema

**GrupoSSI** es una empresa del sector salud que ofrece el servicio de **Zona Protegida**: cuando una organización (centro comercial, empresa, institución) contrata el servicio, GrupoSSI garantiza atención médica de emergencia en sitio y traslado hospitalario ante cualquier incidente que afecte a clientes, transeúntes o personal.

Actualmente, el proceso de cotización se realiza de forma **manual**: cada asesor comercial estima el valor del contrato mensual según su criterio y experiencia, sin una metodología estandarizada ni herramienta de apoyo.

| Problema actual | Impacto |
|---|---|
| Cotización manual sin estandarización | Precios inconsistentes entre asesores para clientes similares |
| Dependencia del criterio individual | Riesgo de pérdidas si el precio es muy bajo, o perder clientes si es muy alto |
| Proceso lento (puede tomar días) | El cliente puede irse con la competencia antes de recibir la oferta |
| No hay trazabilidad de las decisiones | Imposible auditar o mejorar el proceso comercial |
| Escalabilidad limitada | Para crecer hay que contratar más asesores expertos |

---

## Solución

Este proyecto construye un **modelo de regresión supervisada** que, a partir de las características del cliente, predice automáticamente el valor del contrato mensual. El modelo se despliega como una **aplicación web** que los asesores usan desde una tablet durante la visita comercial.

**Con el cotizador automático:**
- El asesor entrega el precio al cliente en el mismo momento de la visita
- El precio siempre es coherente con el mercado y los costos reales
- La empresa puede escalar su fuerza comercial sin perder calidad
- Más contratos firmados = más vidas cubiertas ante emergencias

### Flujo del sistema

```
Datos históricos (340 cotizaciones)
        ↓
Análisis Exploratorio (EDA)
        ↓
Preprocesamiento + Feature Engineering
        ↓
Entrenamiento — Gradient Boosting Regressor
        ↓
API REST (FastAPI) + Interfaz Web
        ↓
Asesor ingresa datos → precio estimado en tiempo real
```

---

## Revisión de Literatura

Se analizaron las dos empresas colombianas más relevantes del mismo sector:

| Empresa | Servicio similar | Cotización automatizada | Usa ML para precios |
|---|---|---|---|
| Grupo EMI | ✅ Área Protegida | ❌ Manual | ❌ No |
| Emermédica S.A. (Grupo AXA Colpatria) | ✅ Área Protegida | ❌ Manual | ❌ No |
| **GrupoSSI (este proyecto)** | ✅ Zona Protegida | ✅ **Automática** | ✅ **Sí** |

**Conclusión:** No existe en Colombia una solución de machine learning para la cotización automática de contratos de Zona Protegida. Este proyecto representa una contribución original al sector y una ventaja competitiva directa para GrupoSSI.

---

## Dataset

| Atributo | Valor |
|---|---|
| Fuente | Histórico de contratos — sistema interno GrupoSSI |
| Registros | 340 cotizaciones reales |
| Variables | 18 columnas (17 features + 1 target) |
| Valores nulos | 0 |
| Variable objetivo | `valor_cotizado` (COP/mes) |

### Variables del modelo

| Variable | Tipo | Descripción |
|---|---|---|
| `departamento` | Categórica | Departamento de la sede |
| `municipio` | Categórica | Municipio de la sede |
| `barrio` | Categórica | Barrio / zona de la sede |
| `area_sede` | Categórica | Tamaño de la sede (1=Pequeña, 2=Grande) |
| `actividad_economica` | Categórica | Sector económico (primario/secundario/terciario) |
| `categoria_economica` | Categórica | Categoría CIIU de la actividad |
| `personal_administrativo` | Numérica | Cantidad de personal administrativo |
| `personal_flotante` | Numérica | Cantidad de personal flotante |
| `personal_operativo` | Numérica | Cantidad de personal operativo |
| `turnos` | Numérica | Número de turnos operativos (0–3) |
| `nivel_riesgo_arl` | Numérica | Nivel de riesgo ARL (0–5) |
| `pct_cumplimiento_sst` | Numérica | % de cumplimiento del programa SST |
| `tiene_brigada` | Binaria | Si tiene brigada de emergencias |
| `tipo_cotizacion` | Categórica | Tipo de cotización |
| `tiene_sedes` | Binaria | Si tiene múltiples sedes |
| `num_sedes` | Numérica | Número total de sedes |
| `numero_sede` | Numérica | Número de la sede cotizada |
| `total_personal` *(engineered)* | Numérica | Suma de los tres tipos de personal |

### Estadísticas descriptivas del target

| Estadístico | Valor |
|---|---|
| Media | $443,889 COP/mes |
| Mediana | $431,190 COP/mes |
| Desv. estándar | $209,206 COP/mes |
| Mínimo | $0 COP/mes |
| Máximo | $998,987 COP/mes |

---

## Modelo de Machine Learning

Se utilizó **Gradient Boosting Regressor** (scikit-learn), seleccionado por su desempeño superior en datasets tabulares pequeños frente a alternativas como regresión lineal o Random Forest.

```python
GradientBoostingRegressor(
    n_estimators=300,
    max_depth=4,
    learning_rate=0.05,
    subsample=0.8,
    random_state=42,
)
```

**Feature engineering aplicado:** se creó la variable `total_personal` como suma de los tres tipos de personal, capturando el efecto combinado del tamaño de la fuerza laboral sobre el precio.

---

## Arquitectura del Proyecto

```
cotizador/
├── app/
│   ├── main.py                  ← FastAPI + ciclo de vida
│   ├── core/config.py           ← Configuración (pydantic-settings)
│   ├── api/routes/
│   │   ├── views.py             ← Ruta HTML (GET /)
│   │   └── cotizacion.py        ← API de predicción (POST /api/cotizar)
│   ├── schemas/cotizacion.py    ← Validación de entrada/salida (Pydantic)
│   ├── services/predictor.py    ← Servicio singleton del modelo
│   └── data/labels.json         ← Etiquetas legibles para la UI
├── ml/
│   └── trainer.py               ← Pipeline de entrenamiento
├── models/                      ← model.pkl + metadata.pkl (generados)
├── scripts/
│   └── train_model.py           ← Script de entrenamiento
├── templates/
│   ├── base.html
│   └── index.html               ← Formulario de cotización
├── static/
│   └── style.css                ← Estilos (tema oscuro)
├── dataset_zona_protegida.csv
├── requirements.txt
├── render.yaml                  ← Configuración de despliegue en Render
└── runtime.txt                  ← Python 3.11.9
```

---

## Instalación y Ejecución Local

**Requisitos:** Anaconda / Python 3.11+

```bash
# 1. Crear y activar entorno
conda create -n cotizador python=3.11 -y
conda activate cotizador

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Entrenar el modelo
python scripts/train_model.py

# 4. Levantar el servidor
uvicorn app.main:app --reload
```

Abrir en el navegador: `http://localhost:8000`

### Endpoints disponibles

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/` | Interfaz web del cotizador |
| `POST` | `/api/cotizar` | Predicción vía JSON |
| `GET` | `/docs` | Documentación Swagger UI |
| `GET` | `/redoc` | Documentación ReDoc |

---

## Despliegue en Render

1. Subir el proyecto a GitHub
2. Conectar el repositorio en [render.com](https://render.com) como **Web Service**
3. Render detecta automáticamente `render.yaml`:
   - **Build:** instala dependencias y entrena el modelo
   - **Start:** levanta el servidor con uvicorn

El modelo se re-entrena en cada deploy con los datos más recientes del CSV.

---

## Dependencias principales

| Paquete | Uso |
|---|---|
| `fastapi` | Framework web y API REST |
| `uvicorn` | Servidor ASGI |
| `jinja2` | Templates HTML |
| `scikit-learn` | Modelo de ML |
| `pandas` / `numpy` | Procesamiento de datos |
| `joblib` | Serialización del modelo |
| `pydantic-settings` | Configuración tipada |
