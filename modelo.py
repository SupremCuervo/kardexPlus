# ============================================
#  Chatbot AppKardex - Modelo Mejorado v2
#  Keras + TensorFlow Lite con LSTM
#  Mejoras: Vocabulario expandido, LSTM, Data Augmentation
# ============================================

# IMPORTANTE: Instalar TensorFlow 2.16.1 para compatibilidad con Android
# Ejecutar en Colab: !pip install -q "tensorflow==2.16.1" "numpy==1.26.4"

import json
import numpy as np
import pandas as pd
import tensorflow as tf

# Verificar versión de TensorFlow
print(f"TensorFlow version: {tf.__version__}")
if tf.__version__ != "2.16.1":
    print("⚠️  ADVERTENCIA: Se recomienda usar TensorFlow 2.16.1 para compatibilidad con Android")
    print("   Ejecuta: !pip install -q 'tensorflow==2.16.1' 'numpy==1.26.4'")
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout, GlobalMaxPooling1D
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle
import unicodedata
import random

# ============================================
# 1. CONFIGURACIÓN MEJORADA
# ============================================

VOCAB_SIZE = 2000  # Aumentado de 1000
MAX_LENGTH = 30    # Aumentado de 20
EMBEDDING_DIM = 128
LSTM_UNITS = 128
EPOCHS = 100
BATCH_SIZE = 32
VALIDATION_SPLIT = 0.2

# Categorías de AppKardex (DEBE coincidir con Android)
INTENTS = [
    "registro_alumno",      # 0
    "promedios",            # 1
    "pdf",                  # 2
    "registro_maestro",     # 3
    "estados_usuario",      # 4
    "calificaciones",       # 5
    "problemas_login",      # 6
    "panel_maestro",        # 7
]

# ============================================
# 2. FUNCIONES DE PREPROCESAMIENTO MEJORADAS
# ============================================

def normalize(text: str) -> str:
    """Normaliza texto: quita acentos, pasa a minúsculas, limpia caracteres."""
    if text is None:
        text = ""
    # Quitar acentos
    text = unicodedata.normalize("NFD", text)
    text = "".join(ch for ch in text if unicodedata.category(ch) != "Mn")
    # A minúsculas
    text = text.lower()
    # Limpiar caracteres especiales (mantener letras, números y espacios)
    text = ''.join(c if c.isalnum() or c.isspace() else ' ' for c in text)
    # Normalizar espacios múltiples
    text = ' '.join(text.split())
    return text

def augment_data(text: str, category: str) -> list:
    """
    Aumenta los datos con variaciones del texto.
    Retorna lista de tuplas (texto_aumentado, categoria)
    """
    augmented = []
    text_norm = normalize(text)
    
    # Original
    augmented.append((text_norm, category))
    
    # Variaciones con mayúsculas
    augmented.append((text_norm.upper(), category))
    augmented.append((text_norm.capitalize(), category))
    
    # Agregar prefijos comunes
    prefixes = ["quiero", "necesito", "como", "donde", "cuando", "por favor"]
    for prefix in prefixes:
        if not text_norm.startswith(prefix):
            augmented.append((f"{prefix} {text_norm}", category))
    
    # Variaciones con "me" / "mi" / "mis"
    if not text_norm.startswith("mi ") and not text_norm.startswith("mis "):
        augmented.append((f"mi {text_norm}", category))
        if text_norm.endswith("s"):
            augmented.append((f"mis {text_norm}", category))
    
    return augmented

# ============================================
# 3. CARGA DE DATOS DE ENTRENAMIENTO
# ============================================

def load_training_data(json_file="datos_entrenamiento_expandidos.json"):
    """
    Carga los datos de entrenamiento desde el archivo JSON.
    Retorna lista de tuplas (texto, categoria)
    """
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        samples = []
        for item in data.get("training_data", []):
            text = item.get("input", "").strip()
            category = item.get("category", "").strip()
            
            if text and category:
                # Normalizar
                text_norm = normalize(text)
                samples.append((text_norm, category))
        
        print(f"✅ Datos cargados: {len(samples)} ejemplos")
        return samples
    
    except FileNotFoundError:
        print(f"⚠️  Archivo {json_file} no encontrado. Usando datos básicos.")
        return load_basic_data()
    except Exception as e:
        print(f"❌ Error al cargar datos: {e}")
        return load_basic_data()

def load_basic_data():
    """Datos básicos si no se encuentra el archivo JSON."""
    return [
        ("registro alumno", "registro_alumno"),
        ("como me registro como alumno", "registro_alumno"),
        ("mis calificaciones", "calificaciones"),
        ("ver calificaciones", "calificaciones"),
        ("promedio", "promedios"),
        ("como se calcula el promedio", "promedios"),
        ("pdf", "pdf"),
        ("kardex", "pdf"),
        ("registro maestro", "registro_maestro"),
        ("contraseña maestros", "registro_maestro"),
        ("no puedo iniciar sesion", "problemas_login"),
        ("error login", "problemas_login"),
        ("como calificar", "panel_maestro"),
        ("calificar alumnos", "panel_maestro"),
        ("estado solicitud", "estados_usuario"),
        ("estado pendiente", "estados_usuario"),
    ]

# ============================================
# 4. PREPARACIÓN DE DATOS CON AUMENTO
# ============================================

print("=" * 60)
print("CARGANDO Y PREPARANDO DATOS")
print("=" * 60)

# Cargar datos
samples = load_training_data()

# Aumentar datos
print("\n🔄 Aumentando datos...")
augmented_samples = []
for text, category in samples:
    augmented = augment_data(text, category)
    augmented_samples.extend(augmented)

print(f"✅ Ejemplos después de aumento: {len(augmented_samples)}")

# Separar textos y categorías
texts = [text for text, _ in augmented_samples]
categories = [cat for _, cat in augmented_samples]

# Verificar distribución
print("\n📊 Distribución por categoría:")
from collections import Counter
cat_counts = Counter(categories)
for cat, count in sorted(cat_counts.items()):
    print(f"  {cat}: {count} ejemplos")

# Codificar categorías
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(categories)
num_categories = len(label_encoder.classes_)

print(f"\n✅ Categorías: {num_categories}")
print(f"   {list(label_encoder.classes_)}")

# Tokenizar textos
print("\n🔤 Tokenizando textos...")
tokenizer = Tokenizer(num_words=VOCAB_SIZE, oov_token="<OOV>")
tokenizer.fit_on_texts(texts)

# Convertir textos a secuencias
sequences = tokenizer.texts_to_sequences(texts)
X = pad_sequences(sequences, maxlen=MAX_LENGTH, padding='post', truncating='post')

print(f"✅ Vocabulario: {len(tokenizer.word_index)} palabras únicas")
print(f"✅ Shape X: {X.shape}")
print(f"✅ Shape y: {y_encoded.shape}")

# Dividir en train/validation
X_train, X_val, y_train, y_val = train_test_split(
    X, y_encoded,
    test_size=VALIDATION_SPLIT,
    random_state=42,
    stratify=y_encoded
)

print(f"\n📦 Datos de entrenamiento:")
print(f"   Train: {X_train.shape[0]} ejemplos")
print(f"   Validation: {X_val.shape[0]} ejemplos")

# ============================================
# 5. MODELO MEJORADO (Compatible con TFLite)
# ============================================

print("\n" + "=" * 60)
print("CREANDO MODELO MEJORADO")
print("=" * 60)

# Usar modelo con LSTM simple (sin return_sequences) para mejor compatibilidad TFLite
# O usar GlobalMaxPooling si LSTM da problemas
# RECOMENDADO: Usar False para máxima compatibilidad
USE_LSTM = False  # Cambiar a True solo si necesitas mejor precisión

if USE_LSTM:
    model = Sequential([
        # Embedding layer (mejorado)
        Embedding(
            input_dim=VOCAB_SIZE,
            output_dim=EMBEDDING_DIM,
            input_length=MAX_LENGTH,
            mask_zero=True
        ),
        
        # LSTM simple (sin return_sequences para mejor compatibilidad TFLite)
        LSTM(
            LSTM_UNITS,
            dropout=0.2,
            recurrent_dropout=0.2
        ),
        
        # Capas densas
        Dense(128, activation='relu'),
        Dropout(0.3),
        Dense(64, activation='relu'),
        Dropout(0.3),
        
        # Capa de salida (softmax para clasificación)
        Dense(num_categories, activation='softmax')
    ])
else:
    # Modelo alternativo con GlobalMaxPooling (100% compatible con TFLite)
    model = Sequential([
        Embedding(
            input_dim=VOCAB_SIZE,
            output_dim=EMBEDDING_DIM,
            input_length=MAX_LENGTH,
            mask_zero=True
        ),
        GlobalMaxPooling1D(),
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

print("\n📋 Resumen del modelo:")
model.summary()

# ============================================
# 6. ENTRENAMIENTO CON CALLBACKS
# ============================================

print("\n" + "=" * 60)
print("ENTRENANDO MODELO")
print("=" * 60)

# Callbacks para mejorar el entrenamiento
callbacks = [
    EarlyStopping(
        monitor='val_loss',
        patience=10,
    restore_best_weights=True,
        verbose=1
    ),
    ReduceLROnPlateau(
        monitor='val_loss',
        factor=0.5,
        patience=5,
        min_lr=0.0001,
        verbose=1
    )
]

# Entrenar
history = model.fit(
    X_train, y_train,
    batch_size=BATCH_SIZE,
    epochs=EPOCHS,
    validation_data=(X_val, y_val),
    callbacks=callbacks,
    verbose=1
)

# ============================================
# 7. EVALUACIÓN
# ============================================

print("\n" + "=" * 60)
print("EVALUANDO MODELO")
print("=" * 60)

train_loss, train_acc = model.evaluate(X_train, y_train, verbose=0)
val_loss, val_acc = model.evaluate(X_val, y_val, verbose=0)

print(f"\n📊 Resultados:")
print(f"   Train Accuracy: {train_acc:.4f} ({train_acc*100:.2f}%)")
print(f"   Train Loss:     {train_loss:.4f}")
print(f"   Val Accuracy:   {val_acc:.4f} ({val_acc*100:.2f}%)")
print(f"   Val Loss:       {val_loss:.4f}")

# Predicciones de ejemplo
print("\n🧪 Pruebas de predicción:")
test_phrases = [
    "quiero registrarme como alumno",
    "mis calificaciones",
    "como se calcula el promedio",
    "generar pdf",
    "no puedo iniciar sesion",
    "como calificar alumnos",
    "estado pendiente",
    "contraseña maestros"
]

for phrase in test_phrases:
    text_norm = normalize(phrase)
    sequence = tokenizer.texts_to_sequences([text_norm])
    padded = pad_sequences(sequence, maxlen=MAX_LENGTH, padding='post', truncating='post')
    
    prediction = model.predict(padded, verbose=0)
    category_id = np.argmax(prediction[0])
    confidence = prediction[0][category_id]
    category = label_encoder.inverse_transform([category_id])[0]
    
    print(f"   '{phrase}' → {category} ({confidence:.4f})")

# ============================================
# 8. GUARDAR MODELO Y ARCHIVOS
# ============================================

print("\n" + "=" * 60)
print("GUARDANDO ARCHIVOS")
print("=" * 60)

# Convertir a TensorFlow Lite
print("\n📦 Convirtiendo a TensorFlow Lite...")

try:
    # Intentar conversión estándar primero
    converter = tf.lite.TFLiteConverter.from_keras_model(model)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    tflite_model = converter.convert()
    print("✅ Conversión exitosa (método estándar)")
except Exception as e:
    print(f"⚠️  Error con conversión estándar: {e}")
    print("🔄 Intentando con SELECT_TF_OPS...")
    try:
        # Intentar con SELECT_TF_OPS para LSTM
converter = tf.lite.TFLiteConverter.from_keras_model(model)
        converter.optimizations = [tf.lite.Optimize.DEFAULT]
        converter.target_spec.supported_ops = [
            tf.lite.OpsSet.TFLITE_BUILTINS,
            tf.lite.OpsSet.SELECT_TF_OPS
        ]
        converter._experimental_lower_tensor_list_ops = False
tflite_model = converter.convert()
        print("✅ Conversión exitosa con SELECT_TF_OPS")
        print("⚠️  NOTA: Este modelo requiere TensorFlow Lite con SELECT_TF_OPS en Android")
    except Exception as e2:
        print(f"⚠️  Error con SELECT_TF_OPS: {e2}")
        print("🔄 Creando modelo simplificado (100% compatible con TFLite)...")
        
        # Crear modelo alternativo más compatible
        model_simple = Sequential([
            Embedding(
                input_dim=VOCAB_SIZE,
                output_dim=EMBEDDING_DIM,
                input_length=MAX_LENGTH,
                mask_zero=True
            ),
            GlobalMaxPooling1D(),  # En lugar de LSTM
            Dense(128, activation='relu'),
            Dropout(0.3),
            Dense(64, activation='relu'),
            Dropout(0.3),
            Dense(num_categories, activation='softmax')
        ])
        
        model_simple.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        # Entrenar modelo simplificado
        print("📚 Entrenando modelo simplificado (compatible con TFLite)...")
        model_simple.fit(
            X_train, y_train,
            batch_size=BATCH_SIZE,
            epochs=30,
            validation_data=(X_val, y_val),
            verbose=1,
            callbacks=[
                EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
            ]
        )
        
        # Evaluar modelo simplificado
        simple_val_loss, simple_val_acc = model_simple.evaluate(X_val, y_val, verbose=0)
        print(f"✅ Modelo simplificado - Accuracy: {simple_val_acc:.4f}")
        
        # Convertir modelo simplificado
        converter_simple = tf.lite.TFLiteConverter.from_keras_model(model_simple)
        converter_simple.optimizations = [tf.lite.Optimize.DEFAULT]
        tflite_model = converter_simple.convert()
        print("✅ Conversión exitosa con modelo simplificado")
        
        # Usar el modelo simplificado para las pruebas
        model = model_simple

# Guardar modelo TFLite
tflite_filename = "appkardex_chatbot_improved.tflite"
with open(tflite_filename, 'wb') as f:
    f.write(tflite_model)
print(f"✅ Modelo TFLite guardado: {tflite_filename}")

# Guardar tokenizer (pickle para Python)
tokenizer_filename = "appkardex_tokenizer_improved.pkl"
with open(tokenizer_filename, 'wb') as f:
    pickle.dump(tokenizer, f)
print(f"✅ Tokenizer guardado: {tokenizer_filename}")

# Guardar tokenizer en JSON (para Android)
tokenizer_json_filename = "appkardex_tokenizer_improved.json"
tokenizer_json = {
    "word_index": tokenizer.word_index
}
with open(tokenizer_json_filename, 'w', encoding='utf-8') as f:
    json.dump(tokenizer_json, f, ensure_ascii=False, indent=2)
print(f"✅ Tokenizer JSON guardado: {tokenizer_json_filename}")

# Guardar metadatos del modelo
metadata_filename = "appkardex_model_info_improved.json"
metadata = {
    "vocab_size": VOCAB_SIZE,
    "max_length": MAX_LENGTH,
    "categories": label_encoder.classes_.tolist(),
    "category_to_id": {cat: int(id) for id, cat in enumerate(label_encoder.classes_)},
    "id_to_category": {str(id): cat for id, cat in enumerate(label_encoder.classes_)},
    "all_responses": []  # Se puede agregar después si se necesita
}

# Agregar respuestas variadas (cargar desde el JSON original si existe)
try:
    with open("app/src/main/assets/appkardex_model_info.json", 'r', encoding='utf-8') as f:
        original_metadata = json.load(f)
        if "respuestas_variadas" in original_metadata:
            metadata["respuestas_variadas"] = original_metadata["respuestas_variadas"]
except:
    print("⚠️  No se encontró archivo de respuestas original, se creará sin respuestas_variadas")

with open(metadata_filename, 'w', encoding='utf-8') as f:
    json.dump(metadata, f, ensure_ascii=False, indent=2)
print(f"✅ Metadatos guardados: {metadata_filename}")

# ============================================
# 9. RESUMEN FINAL
# ============================================

print("\n" + "=" * 60)
print("✅ ENTRENAMIENTO COMPLETADO")
print("=" * 60)
print(f"\n📁 Archivos generados:")
print(f"   1. {tflite_filename} - Modelo TensorFlow Lite")
print(f"   2. {tokenizer_filename} - Tokenizer (pickle)")
print(f"   3. {tokenizer_json_filename} - Tokenizer (JSON para Android)")
print(f"   4. {metadata_filename} - Metadatos del modelo")
print(f"\n📊 Métricas finales:")
print(f"   Accuracy: {val_acc:.4f} ({val_acc*100:.2f}%)")
print(f"   Loss: {val_loss:.4f}")
print(f"\n💡 Próximos pasos:")
print(f"   1. Reemplaza los archivos en app/src/main/assets/")
print(f"   2. Actualiza ChatbotModelHelper.java si es necesario")
print(f"   3. Prueba el modelo en la aplicación")
print("\n" + "=" * 60)
