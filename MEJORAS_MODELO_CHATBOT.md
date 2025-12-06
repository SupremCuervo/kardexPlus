# Guía Completa para Mejorar el Modelo del Chatbot AppKardex

## 📋 Tabla de Contenidos
1. [Análisis del Modelo Actual](#análisis-del-modelo-actual)
2. [Recomendaciones de Mejora](#recomendaciones-de-mejora)
3. [Datos de Entrenamiento Expandidos](#datos-de-entrenamiento-expandidos)
4. [Técnicas de Aumento de Datos](#técnicas-de-aumento-de-datos)
5. [Mejoras en la Arquitectura](#mejoras-en-la-arquitectura)
6. [Código Python para Colab](#código-python-para-colab)
7. [Métricas de Evaluación](#métricas-de-evaluación)

---

## 🔍 Análisis del Modelo Actual

### Estado Actual:
- **Tipo**: Clasificador de texto (Text Classification)
- **Arquitectura**: Probablemente Dense/MLP o CNN simple
- **Vocabulario**: 1000 palabras
- **Max Length**: 20 tokens
- **Categorías**: 8 clases
- **Problemas identificados**:
  - Vocabulario limitado (1000 palabras)
  - Max length corto (20 tokens)
  - Posible falta de datos de entrenamiento
  - No maneja sinónimos ni variaciones lingüísticas
  - No tiene contexto de conversación

---

## 🚀 Recomendaciones de Mejora

### 1. **Aumentar el Vocabulario**
- **Actual**: 1000 palabras
- **Recomendado**: 2000-3000 palabras
- **Razón**: Más palabras = mejor comprensión de variaciones

### 2. **Aumentar Max Length**
- **Actual**: 20 tokens
- **Recomendado**: 30-50 tokens
- **Razón**: Permite frases más largas y complejas

### 3. **Mejorar Preprocesamiento**
- Normalización de acentos
- Manejo de sinónimos
- Stemming/Lemmatización
- Manejo de números y fechas

### 4. **Aumentar Datos de Entrenamiento**
- Mínimo 50-100 ejemplos por categoría
- Variaciones de cada frase
- Diferentes estilos de escritura
- Errores comunes de escritura

### 5. **Mejorar Arquitectura del Modelo**
- Usar Embeddings pre-entrenados (Word2Vec, GloVe)
- Agregar capas de atención
- Usar LSTM/GRU para contexto
- Considerar Transformer pequeño

---

## 📊 Datos de Entrenamiento Expandidos

### Estructura de Datos Recomendada

```json
{
  "input": "frase del usuario",
  "category": "categoria_asociada",
  "variations": [
    "variación 1",
    "variación 2",
    "variación 3"
  ]
}
```

### Datos Expandidos por Categoría

#### 1. **registro_alumno** (50+ ejemplos)

```json
[
  {
    "input": "registro alumno",
    "category": "registro_alumno",
    "variations": [
      "como me registro como alumno",
      "quiero registrarme como estudiante",
      "inscribirme como alumno",
      "nuevo alumno",
      "matricular alumno",
      "inscripcion estudiante",
      "registrarse como alumno",
      "ser alumno appkardex",
      "proceso registro alumno",
      "quiero ser alumno",
      "como inscribirme",
      "inscripcion nueva",
      "registro nuevo alumno",
      "quiero estudiar",
      "inscribirme en la app",
      "registro de estudiantes",
      "como me inscribo",
      "quiero ser estudiante",
      "inscripcion alumnos",
      "registro de alumnos",
      "como registrarse",
      "inscribirse como estudiante",
      "nuevo registro alumno",
      "matricula alumno",
      "inscripcion como alumno",
      "registro estudiante nuevo",
      "quiero registrarme",
      "inscripcion de alumnos",
      "registro para alumnos",
      "como ser alumno",
      "inscribirme estudiante",
      "registro nuevo estudiante",
      "quiero inscribirme",
      "inscripcion nueva alumno",
      "registro de estudiante",
      "como matricularme",
      "inscribirse alumno",
      "registro alumnos nuevos",
      "quiero ser alumno nuevo",
      "inscripcion como estudiante",
      "registro para estudiantes",
      "como inscribirse",
      "inscribirme nuevo alumno",
      "registro de nuevo alumno",
      "quiero registrarme como alumno",
      "inscripcion de estudiantes",
      "registro estudiante",
      "como ser estudiante",
      "inscribirse nuevo estudiante",
      "registro para nuevo alumno"
    ]
  }
]
```

#### 2. **calificaciones** (50+ ejemplos)

```json
[
  {
    "input": "mis calificaciones",
    "category": "calificaciones",
    "variations": [
      "ver calificaciones",
      "calificaciones parciales",
      "notas",
      "mis notas",
      "ver mis notas",
      "calificaciones actuales",
      "mis calificaciones parciales",
      "ver mis calificaciones",
      "consultar calificaciones",
      "calificaciones del semestre",
      "notas parciales",
      "mis calificaciones actuales",
      "ver notas",
      "calificaciones de materias",
      "mis notas parciales",
      "calificaciones p1 p2 p3",
      "ver calificaciones parciales",
      "notas del semestre",
      "mis calificaciones semestre",
      "calificaciones por materia",
      "ver mis notas parciales",
      "calificaciones actuales",
      "notas de materias",
      "mis calificaciones materias",
      "ver calificaciones materias",
      "calificaciones parcial 1",
      "calificaciones parcial 2",
      "calificaciones parcial 3",
      "notas parcial 1",
      "notas parcial 2",
      "notas parcial 3",
      "ver parcial 1",
      "ver parcial 2",
      "ver parcial 3",
      "calificaciones p1",
      "calificaciones p2",
      "calificaciones p3",
      "notas p1",
      "notas p2",
      "notas p3",
      "calificaciones actuales semestre",
      "mis notas del semestre",
      "calificaciones por parcial",
      "ver todas mis calificaciones",
      "consultar mis notas",
      "calificaciones completas",
      "todas mis calificaciones",
      "ver todas las notas",
      "calificaciones de todas las materias",
      "mis calificaciones todas materias"
    ]
  }
]
```

#### 3. **promedios** (50+ ejemplos)

```json
[
  {
    "input": "promedio",
    "category": "promedios",
    "variations": [
      "como se calcula el promedio",
      "promedio final",
      "aprobacion",
      "promedio de materias",
      "calcular promedio",
      "promedio semestre",
      "promedio final materia",
      "como calcular promedio",
      "promedio para aprobar",
      "promedio minimo",
      "promedio necesario",
      "promedio de aprobacion",
      "promedio requerido",
      "promedio final semestre",
      "calculo promedio",
      "promedio materias",
      "promedio todas materias",
      "promedio general",
      "promedio acumulado",
      "promedio parciales",
      "promedio p1 p2 p3",
      "promedio de parciales",
      "calcular promedio parciales",
      "promedio final materia",
      "promedio para pasar",
      "promedio minimo aprobar",
      "promedio necesario aprobar",
      "promedio requerido aprobar",
      "promedio de aprobacion",
      "promedio para avanzar",
      "promedio semestre siguiente",
      "promedio reinscripcion",
      "promedio para reinscribirme",
      "promedio minimo semestre",
      "promedio todas materias",
      "promedio general semestre",
      "promedio acumulado semestre",
      "calculo promedio final",
      "formula promedio",
      "como se promedia",
      "promedio de calificaciones",
      "promedio notas",
      "promedio calificaciones parciales",
      "promedio p1 p2 p3",
      "promedio tres parciales",
      "promedio calculo automatico",
      "promedio sistema calcula",
      "promedio automatico",
      "promedio se calcula solo"
    ]
  }
]
```

#### 4. **pdf** (50+ ejemplos)

```json
[
  {
    "input": "pdf",
    "category": "pdf",
    "variations": [
      "kardex",
      "imprimir kardex",
      "generar pdf",
      "documento academico",
      "kardex pdf",
      "imprimir pdf",
      "generar kardex",
      "descargar kardex",
      "kardex academico",
      "pdf kardex",
      "imprimir documento",
      "generar documento",
      "kardex digital",
      "pdf academico",
      "documento pdf",
      "imprimir documento academico",
      "generar documento academico",
      "kardex en pdf",
      "pdf de kardex",
      "descargar pdf",
      "imprimir kardex pdf",
      "generar kardex pdf",
      "kardex formato pdf",
      "pdf formato kardex",
      "documento kardex",
      "imprimir mi kardex",
      "generar mi kardex",
      "descargar mi kardex",
      "kardex personal",
      "pdf personal",
      "documento personal",
      "imprimir mi documento",
      "generar mi documento",
      "kardex completo",
      "pdf completo",
      "documento completo",
      "kardex semestre",
      "pdf semestre",
      "documento semestre",
      "kardex actual",
      "pdf actual",
      "documento actual",
      "imprimir kardex actual",
      "generar kardex actual",
      "kardex con calificaciones",
      "pdf con calificaciones",
      "documento con calificaciones",
      "kardex materias",
      "pdf materias",
      "documento materias",
      "kardex todas materias"
    ]
  }
]
```

#### 5. **registro_maestro** (50+ ejemplos)

```json
[
  {
    "input": "registro maestro",
    "category": "registro_maestro",
    "variations": [
      "soy profesor quiero registrarme",
      "contraseña maestros",
      "quiero ser maestro",
      "registro profesor",
      "inscribirme como maestro",
      "registro docente",
      "inscribirme como profesor",
      "registro como maestro",
      "registro como profesor",
      "registro como docente",
      "quiero ser profesor",
      "quiero ser docente",
      "inscribirme maestro",
      "inscribirme profesor",
      "inscribirme docente",
      "nuevo maestro",
      "nuevo profesor",
      "nuevo docente",
      "registro nuevo maestro",
      "registro nuevo profesor",
      "registro nuevo docente",
      "contraseña para maestros",
      "clave maestros",
      "password maestros",
      "codigo maestros",
      "contraseña registro maestro",
      "clave registro maestro",
      "password registro maestro",
      "codigo registro maestro",
      "contraseña para registro",
      "clave para registro",
      "password para registro",
      "codigo para registro",
      "registro con contraseña",
      "registro con clave",
      "registro con password",
      "registro con codigo",
      "como registrarse maestro",
      "como registrarse profesor",
      "como registrarse docente",
      "proceso registro maestro",
      "proceso registro profesor",
      "proceso registro docente",
      "pasos registro maestro",
      "pasos registro profesor",
      "pasos registro docente",
      "registro maestros appkardex",
      "registro profesores appkardex",
      "registro docentes appkardex",
      "inscribirse como maestro",
      "inscribirse como profesor",
      "inscribirse como docente"
    ]
  }
]
```

#### 6. **problemas_login** (50+ ejemplos)

```json
[
  {
    "input": "no puedo iniciar sesion",
    "category": "problemas_login",
    "variations": [
      "error login",
      "problema acceso",
      "no me deja entrar",
      "no puedo entrar",
      "error al iniciar sesion",
      "problema iniciar sesion",
      "no puedo acceder",
      "error acceso",
      "problema acceso app",
      "no puedo loguearme",
      "error al loguearme",
      "problema logueo",
      "no me deja loguear",
      "error iniciar sesion",
      "problema iniciar sesion",
      "no puedo iniciar",
      "error al entrar",
      "problema entrar",
      "no me deja iniciar",
      "error acceso app",
      "problema acceso aplicacion",
      "no puedo acceder app",
      "error al acceder",
      "problema acceder",
      "no me deja acceder",
      "error login google",
      "problema login google",
      "no puedo login google",
      "error autenticacion google",
      "problema autenticacion google",
      "no puedo autenticar google",
      "error cuenta google",
      "problema cuenta google",
      "no puedo usar cuenta google",
      "error sesion google",
      "problema sesion google",
      "no puedo sesion google",
      "error conexion",
      "problema conexion",
      "no puedo conectar",
      "error internet",
      "problema internet",
      "no tengo conexion",
      "error red",
      "problema red",
      "no puedo conectar red",
      "error wifi",
      "problema wifi",
      "no puedo conectar wifi",
      "error datos moviles",
      "problema datos moviles",
      "no puedo usar datos"
    ]
  }
]
```

#### 7. **panel_maestro** (50+ ejemplos)

```json
[
  {
    "input": "como calificar",
    "category": "panel_maestro",
    "variations": [
      "panel maestro",
      "calificar alumnos",
      "proceso calificacion",
      "como calificar alumnos",
      "calificar estudiantes",
      "poner calificaciones",
      "ingresar calificaciones",
      "calificar materias",
      "calificar parciales",
      "calificar parcial 1",
      "calificar parcial 2",
      "calificar parcial 3",
      "calificar p1",
      "calificar p2",
      "calificar p3",
      "poner notas",
      "ingresar notas",
      "calificar notas",
      "calificar estudiantes",
      "calificar alumnos grupo",
      "calificar grupo",
      "calificar materias grupo",
      "calificar alumnos materia",
      "calificar materia",
      "calificar estudiantes materia",
      "calificar alumnos parcial",
      "calificar parcial",
      "calificar estudiantes parcial",
      "proceso calificar",
      "como poner calificaciones",
      "como ingresar calificaciones",
      "como calificar estudiantes",
      "como calificar alumnos",
      "como poner notas",
      "como ingresar notas",
      "proceso poner calificaciones",
      "proceso ingresar calificaciones",
      "proceso calificar alumnos",
      "proceso calificar estudiantes",
      "pasos calificar",
      "pasos poner calificaciones",
      "pasos ingresar calificaciones",
      "pasos calificar alumnos",
      "pasos calificar estudiantes",
      "calificar en app",
      "calificar en aplicacion",
      "calificar en appkardex",
      "calificar usando app",
      "calificar usando aplicacion",
      "calificar usando appkardex",
      "panel calificaciones",
      "panel calificar",
      "panel poner calificaciones"
    ]
  }
]
```

#### 8. **estados_usuario** (50+ ejemplos)

```json
[
  {
    "input": "estado solicitud",
    "category": "estados_usuario",
    "variations": [
      "estado pendiente",
      "cuando me aprueban",
      "estado aprobado",
      "mi estado",
      "estado registro",
      "estado solicitud",
      "estado aprobacion",
      "estado usuario",
      "estado cuenta",
      "estado perfil",
      "estado actual",
      "estado mi cuenta",
      "estado mi perfil",
      "estado mi registro",
      "estado mi solicitud",
      "estado mi aprobacion",
      "estado pendiente",
      "estado aprobado",
      "estado rechazado",
      "estado activo",
      "estado inactivo",
      "estado validacion",
      "estado revision",
      "estado proceso",
      "estado tramite",
      "cuando me aprueban",
      "cuando me validan",
      "cuando me revisan",
      "cuando me activan",
      "cuando me aprueban cuenta",
      "cuando me validan cuenta",
      "cuando me revisan cuenta",
      "cuando me activan cuenta",
      "tiempo aprobacion",
      "tiempo validacion",
      "tiempo revision",
      "tiempo activacion",
      "cuanto tarda aprobacion",
      "cuanto tarda validacion",
      "cuanto tarda revision",
      "cuanto tarda activacion",
      "tiempo espera aprobacion",
      "tiempo espera validacion",
      "tiempo espera revision",
      "tiempo espera activacion",
      "cuando aprueban solicitud",
      "cuando validan solicitud",
      "cuando revisan solicitud",
      "cuando activan solicitud",
      "proceso aprobacion",
      "proceso validacion",
      "proceso revision",
      "proceso activacion"
    ]
  }
]
```

---

## 🔄 Técnicas de Aumento de Datos

### 1. **Sinónimos**
```python
sinonimos = {
    "registro": ["inscripcion", "matricula", "alta"],
    "alumno": ["estudiante", "alumno", "estudiante"],
    "calificaciones": ["notas", "calificaciones", "puntuaciones"],
    "promedio": ["promedio", "media", "promedio final"],
    "maestro": ["profesor", "docente", "maestro"],
    "pdf": ["documento", "kardex", "archivo"],
    "login": ["iniciar sesion", "loguear", "acceder"],
    "problema": ["error", "fallo", "dificultad"]
}
```

### 2. **Variaciones de Escritura**
- Con y sin acentos: "calificacion" / "calificación"
- Mayúsculas/minúsculas: "REGISTRO" / "registro"
- Errores comunes: "calificasiones" → "calificaciones"
- Abreviaciones: "calif" → "calificaciones"

### 3. **Expansión de Frases**
```python
# Frase original: "mis calificaciones"
# Expansiones:
- "quiero ver mis calificaciones"
- "necesito ver mis calificaciones"
- "como veo mis calificaciones"
- "donde veo mis calificaciones"
- "muestrame mis calificaciones"
```

### 4. **Preguntas Variadas**
```python
# Mismo significado, diferentes formas:
- "como me registro"
- "quiero registrarme"
- "necesito registrarme"
- "debo registrarme"
- "tengo que registrarme"
- "puedo registrarme"
- "como hago para registrarme"
```

---

## 🏗️ Mejoras en la Arquitectura

### Opción 1: Modelo con Embeddings Mejorados

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout, GlobalMaxPooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

def create_improved_model(vocab_size, max_length, num_categories):
    model = Sequential([
        # Embedding mejorado con más dimensiones
        Embedding(input_dim=vocab_size, output_dim=128, input_length=max_length),
        
        # LSTM para capturar contexto
        LSTM(128, return_sequences=True, dropout=0.2, recurrent_dropout=0.2),
        LSTM(64, dropout=0.2, recurrent_dropout=0.2),
        
        # Capas densas
        Dense(128, activation='relu'),
        Dropout(0.3),
        Dense(64, activation='relu'),
        Dropout(0.3),
        
        # Salida
        Dense(num_categories, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model
```

### Opción 2: Modelo con CNN + LSTM (Híbrido)

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Conv1D, MaxPooling1D, LSTM, Dense, Dropout

def create_hybrid_model(vocab_size, max_length, num_categories):
    model = Sequential([
        Embedding(input_dim=vocab_size, output_dim=128, input_length=max_length),
        
        # CNN para capturar patrones locales
        Conv1D(128, 5, activation='relu'),
        MaxPooling1D(2),
        Conv1D(64, 5, activation='relu'),
        MaxPooling1D(2),
        
        # LSTM para contexto
        LSTM(64, dropout=0.2, recurrent_dropout=0.2),
        
        # Capas densas
        Dense(128, activation='relu'),
        Dropout(0.3),
        Dense(num_categories, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model
```

### Opción 3: Modelo Transformer Pequeño

```python
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Embedding, MultiHeadAttention, Dense, Dropout, LayerNormalization, GlobalAveragePooling1D

def create_transformer_model(vocab_size, max_length, num_categories, d_model=128, num_heads=4):
    inputs = Input(shape=(max_length,))
    
    # Embedding
    x = Embedding(vocab_size, d_model)(inputs)
    
    # Transformer block
    attn_output = MultiHeadAttention(num_heads=num_heads, key_dim=d_model)(x, x)
    x = LayerNormalization()(x + attn_output)
    
    x = Dense(d_model * 4, activation='relu')(x)
    x = Dropout(0.1)(x)
    x = Dense(d_model)(x)
    x = LayerNormalization()(x + attn_output)
    
    # Pooling
    x = GlobalAveragePooling1D()(x)
    
    # Clasificación
    x = Dense(128, activation='relu')(x)
    x = Dropout(0.3)(x)
    outputs = Dense(num_categories, activation='softmax')(x)
    
    model = Model(inputs, outputs)
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    return model
```

---

## 💻 Código Python para Colab

### Código Completo Mejorado

```python
# ============================================
# CHATBOT APPKARDEX - MODELO MEJORADO
# ============================================

import json
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout, GlobalMaxPooling1D, Conv1D, MaxPooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
import pickle

# ============================================
# 1. CONFIGURACIÓN
# ============================================

VOCAB_SIZE = 2000  # Aumentado de 1000
MAX_LENGTH = 30   # Aumentado de 20
EMBEDDING_DIM = 128
LSTM_UNITS = 128
EPOCHS = 50
BATCH_SIZE = 32

# ============================================
# 2. CARGA Y PREPARACIÓN DE DATOS
# ============================================

def load_training_data():
    """
    Carga los datos de entrenamiento desde un archivo JSON
    Estructura esperada:
    [
        {
            "input": "frase del usuario",
            "category": "categoria_asociada",
            "variations": ["variacion1", "variacion2", ...]
        },
        ...
    ]
    """
    # Aquí cargarías tu archivo JSON con todos los datos expandidos
    # Por ahora, ejemplo con datos básicos
    data = []
    
    # Ejemplo de datos (reemplazar con tu archivo completo)
    categories_data = {
        "registro_alumno": [
            "registro alumno", "como me registro como alumno", 
            "quiero registrarme como estudiante", "inscribirme como alumno",
            # ... agregar todas las variaciones
        ],
        "calificaciones": [
            "mis calificaciones", "ver calificaciones", "calificaciones parciales",
            # ... agregar todas las variaciones
        ],
        # ... agregar todas las categorías
    }
    
    for category, phrases in categories_data.items():
        for phrase in phrases:
            data.append({
                "input": phrase,
                "category": category
            })
    
    return data

def augment_data(data):
    """
    Aumenta los datos con técnicas de data augmentation
    """
    augmented = []
    
    for item in data:
        text = item["input"].lower()
        category = item["category"]
        
        # Agregar original
        augmented.append({"input": text, "category": category})
        
        # Variaciones sin acentos
        text_no_accents = text.replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")
        if text_no_accents != text:
            augmented.append({"input": text_no_accents, "category": category})
        
        # Variaciones con mayúsculas
        augmented.append({"input": text.upper(), "category": category})
        augmented.append({"input": text.capitalize(), "category": category})
        
        # Agregar palabras comunes
        prefixes = ["quiero", "necesito", "como", "donde", "cuando", "por favor"]
        for prefix in prefixes:
            if not text.startswith(prefix):
                augmented.append({"input": f"{prefix} {text}", "category": category})
    
    return augmented

# ============================================
# 3. PREPROCESAMIENTO
# ============================================

def preprocess_text(text):
    """
    Preprocesa el texto: normalización, limpieza, etc.
    """
    # Convertir a minúsculas
    text = text.lower()
    
    # Remover caracteres especiales (mantener espacios y letras)
    text = ''.join(c if c.isalnum() or c.isspace() else ' ' for c in text)
    
    # Normalizar espacios
    text = ' '.join(text.split())
    
    return text

# ============================================
# 4. ENTRENAMIENTO DEL MODELO
# ============================================

def train_model():
    # Cargar datos
    print("Cargando datos...")
    data = load_training_data()
    
    # Aumentar datos
    print("Aumentando datos...")
    data = augment_data(data)
    print(f"Total de ejemplos después de aumento: {len(data)}")
    
    # Preparar datos
    texts = [preprocess_text(item["input"]) for item in data]
    categories = [item["category"] for item in data]
    
    # Codificar categorías
    label_encoder = LabelEncoder()
    y = label_encoder.fit_transform(categories)
    num_categories = len(label_encoder.classes_)
    
    print(f"Categorías: {num_categories}")
    print(f"Distribución: {np.bincount(y)}")
    
    # Tokenizar textos
    tokenizer = Tokenizer(num_words=VOCAB_SIZE, oov_token="<OOV>")
    tokenizer.fit_on_texts(texts)
    
    # Convertir textos a secuencias
    sequences = tokenizer.texts_to_sequences(texts)
    X = pad_sequences(sequences, maxlen=MAX_LENGTH, padding='post', truncating='post')
    
    # Dividir en train/test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"Train: {len(X_train)}, Test: {len(X_test)}")
    
    # Crear modelo
    print("Creando modelo...")
    model = Sequential([
        Embedding(input_dim=VOCAB_SIZE, output_dim=EMBEDDING_DIM, input_length=MAX_LENGTH),
        LSTM(LSTM_UNITS, return_sequences=True, dropout=0.2, recurrent_dropout=0.2),
        LSTM(LSTM_UNITS // 2, dropout=0.2, recurrent_dropout=0.2),
        Dense(128, activation='relu'),
        Dropout(0.3),
        Dense(64, activation='relu'),
        Dropout(0.3),
        Dense(num_categories, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    print(model.summary())
    
    # Callbacks
    callbacks = [
        EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True),
        ReduceLROnPlateau(monitor='val_loss', factor=0.5, patience=3, min_lr=0.0001)
    ]
    
    # Entrenar
    print("Entrenando modelo...")
    history = model.fit(
        X_train, y_train,
        batch_size=BATCH_SIZE,
        epochs=EPOCHS,
        validation_data=(X_test, y_test),
        callbacks=callbacks,
        verbose=1
    )
    
    # Evaluar
    print("\nEvaluando modelo...")
    test_loss, test_accuracy = model.evaluate(X_test, y_test, verbose=0)
    print(f"Test Accuracy: {test_accuracy:.4f}")
    print(f"Test Loss: {test_loss:.4f}")
    
    # Guardar modelo
    print("\nGuardando modelo...")
    
    # Convertir a TFLite
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    tflite_model = converter.convert()
    
    with open('appkardex_chatbot_improved.tflite', 'wb') as f:
        f.write(tflite_model)
    
    # Guardar tokenizer
    with open('appkardex_tokenizer_improved.pkl', 'wb') as f:
        pickle.dump(tokenizer, f)
    
    # Guardar metadatos
    metadata = {
        "vocab_size": VOCAB_SIZE,
        "max_length": MAX_LENGTH,
        "categories": label_encoder.classes_.tolist(),
        "category_to_id": {cat: int(id) for id, cat in enumerate(label_encoder.classes_)},
        "id_to_category": {str(id): cat for id, cat in enumerate(label_encoder.classes_)}
    }
    
    with open('appkardex_model_info_improved.json', 'w', encoding='utf-8') as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    
    # Exportar tokenizer a JSON (para Android)
    tokenizer_json = {
        "word_index": tokenizer.word_index
    }
    
    with open('appkardex_tokenizer_improved.json', 'w', encoding='utf-8') as f:
        json.dump(tokenizer_json, f, ensure_ascii=False, indent=2)
    
    print("\n✅ Modelo entrenado y guardado exitosamente!")
    print("Archivos generados:")
    print("  - appkardex_chatbot_improved.tflite")
    print("  - appkardex_tokenizer_improved.pkl")
    print("  - appkardex_tokenizer_improved.json")
    print("  - appkardex_model_info_improved.json")
    
    return model, tokenizer, label_encoder, history

# ============================================
# 5. PREDICCIÓN Y PRUEBAS
# ============================================

def predict_category(model, tokenizer, label_encoder, text):
    """
    Predice la categoría de un texto
    """
    # Preprocesar
    text = preprocess_text(text)
    
    # Tokenizar
    sequence = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(sequence, maxlen=MAX_LENGTH, padding='post', truncating='post')
    
    # Predecir
    prediction = model.predict(padded, verbose=0)
    category_id = np.argmax(prediction[0])
    confidence = prediction[0][category_id]
    category = label_encoder.inverse_transform([category_id])[0]
    
    return category, confidence

# ============================================
# 6. EJECUCIÓN
# ============================================

if __name__ == "__main__":
    # Entrenar modelo
    model, tokenizer, label_encoder, history = train_model()
    
    # Probar con ejemplos
    print("\n" + "="*50)
    print("PRUEBAS DE PREDICCIÓN")
    print("="*50)
    
    test_phrases = [
        "quiero registrarme como alumno",
        "mis calificaciones",
        "como se calcula el promedio",
        "generar pdf",
        "no puedo iniciar sesion"
    ]
    
    for phrase in test_phrases:
        category, confidence = predict_category(model, tokenizer, label_encoder, phrase)
        print(f"\nFrase: '{phrase}'")
        print(f"Categoría: {category} (confianza: {confidence:.4f})")
```

---

## 📈 Métricas de Evaluación

### Métricas Recomendadas:

1. **Accuracy**: Precisión general del modelo
2. **Precision por categoría**: Precisión de cada categoría
3. **Recall por categoría**: Cobertura de cada categoría
4. **F1-Score**: Balance entre precisión y recall
5. **Confusion Matrix**: Matriz de confusión para ver errores

### Código para Métricas:

```python
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

def evaluate_model(model, X_test, y_test, label_encoder):
    # Predicciones
    y_pred = model.predict(X_test)
    y_pred_classes = np.argmax(y_pred, axis=1)
    
    # Métricas
    accuracy = accuracy_score(y_test, y_pred_classes)
    print(f"Accuracy: {accuracy:.4f}")
    
    # Reporte por categoría
    print("\nClassification Report:")
    print(classification_report(
        y_test, y_pred_classes,
        target_names=label_encoder.classes_
    ))
    
    # Matriz de confusión
    cm = confusion_matrix(y_test, y_pred_classes)
    print("\nConfusion Matrix:")
    print(cm)
    
    return accuracy, cm
```

---

## 📝 Checklist de Mejoras

- [ ] Aumentar vocabulario a 2000-3000 palabras
- [ ] Aumentar max_length a 30-50 tokens
- [ ] Agregar 50+ ejemplos por categoría
- [ ] Implementar data augmentation
- [ ] Mejorar arquitectura (LSTM/CNN/Transformer)
- [ ] Agregar embeddings pre-entrenados
- [ ] Implementar manejo de sinónimos
- [ ] Agregar normalización de texto mejorada
- [ ] Implementar early stopping
- [ ] Agregar learning rate scheduling
- [ ] Evaluar con métricas completas
- [ ] Probar con datos reales de usuarios

---

## 🎯 Próximos Pasos

1. **Recopilar más datos**: Preguntas reales de usuarios
2. **Entrenar modelo mejorado**: Usar el código proporcionado
3. **Evaluar resultados**: Comparar con modelo anterior
4. **Iterar**: Ajustar hiperparámetros según resultados
5. **Desplegar**: Reemplazar modelo en la app

---

**Nota**: Este documento es una guía completa. Adapta los parámetros según tus necesidades y recursos disponibles.

