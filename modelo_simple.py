# ============================================
#  Chatbot AppKardex - Modelo SIMPLIFICADO
#  Versión fácil y compatible con cualquier TensorFlow
#  Sin LSTM - Solo capas Dense (100% compatible)
# ============================================

import json
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, GlobalMaxPooling1D, Dense, Dropout
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.callbacks import EarlyStopping
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle

# ============================================
# CONFIGURACIÓN SIMPLE
# ============================================

VOCAB_SIZE = 1000      # Vocabulario más pequeño = más rápido
MAX_LENGTH = 20        # Secuencias más cortas = más rápido
EMBEDDING_DIM = 64     # Menos dimensiones = más rápido
EPOCHS = 50            # Menos épocas = más rápido
BATCH_SIZE = 32

# Categorías (DEBE coincidir con Android)
CATEGORIAS = [
    "calificaciones",
    "estados_usuario",
    "panel_maestro",
    "pdf",
    "problemas_login",
    "promedios",
    "registro_alumno",
    "registro_maestro"
]

# ============================================
# CARGAR DATOS
# ============================================

print("📂 Cargando datos...")

with open('datos_entrenamiento_expandidos.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

texts = []
labels = []

for item in data.get("training_data", []):
    text = item.get("input", "").strip().lower()
    category = item.get("category", "").strip()
    
    if text and category:
        texts.append(text)
        labels.append(category)

print(f"✅ {len(texts)} ejemplos cargados")

# ============================================
# PREPROCESAR
# ============================================

print("\n🔤 Tokenizando...")

tokenizer = Tokenizer(num_words=VOCAB_SIZE, oov_token="<OOV>")
tokenizer.fit_on_texts(texts)

sequences = tokenizer.texts_to_sequences(texts)
X = pad_sequences(sequences, maxlen=MAX_LENGTH, padding='post', truncating='post')

label_encoder = LabelEncoder()
y = label_encoder.fit_transform(labels)
num_categories = len(label_encoder.classes_)

print(f"✅ Vocabulario: {len(tokenizer.word_index)} palabras")
print(f"✅ Categorías: {num_categories}")

# Dividir datos
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"✅ Train: {len(X_train)}, Validation: {len(X_val)}")

# ============================================
# MODELO SIMPLE (Sin LSTM)
# ============================================

print("\n🏗️  Creando modelo simple...")

model = Sequential([
    Embedding(VOCAB_SIZE, EMBEDDING_DIM, input_length=MAX_LENGTH),
    GlobalMaxPooling1D(),  # Más simple que LSTM, 100% compatible
    Dense(64, activation='relu'),
    Dropout(0.3),
    Dense(32, activation='relu'),
    Dropout(0.3),
    Dense(num_categories, activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

print("\n📋 Modelo:")
model.summary()

# ============================================
# ENTRENAR
# ============================================

print("\n🚀 Entrenando...")

history = model.fit(
    X_train, y_train,
    batch_size=BATCH_SIZE,
    epochs=EPOCHS,
    validation_data=(X_val, y_val),
    callbacks=[EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)],
    verbose=1
)

# Evaluar
val_loss, val_acc = model.evaluate(X_val, y_val, verbose=0)
print(f"\n✅ Accuracy final: {val_acc:.4f} ({val_acc*100:.2f}%)")

# ============================================
# CONVERTIR A TFLITE
# ============================================

print("\n📦 Convirtiendo a TensorFlow Lite...")

# Método compatible con Python 3.12 y TensorFlow moderno
try:
    # Método 1: Usar concrete function (más compatible con Python 3.12)
    print("🔄 Creando función concreta...")
    
    # Crear una función con firma específica
    @tf.function
    def model_func(input_tensor):
        return model(input_tensor)
    
    # Especificar la forma de entrada
    input_shape = (1, MAX_LENGTH)
    example_input = tf.zeros(input_shape, dtype=tf.int32)
    
    # Obtener función concreta
    concrete_func = model_func.get_concrete_function(
        tf.TensorSpec(shape=[None, MAX_LENGTH], dtype=tf.int32)
    )
    
    # Convertir desde concrete function
    print("🔄 Convirtiendo a TFLite...")
    converter = tf.lite.TFLiteConverter.from_concrete_functions([concrete_func])
    tflite_model = converter.convert()
    
    print("✅ Conversión exitosa")
    
except Exception as e1:
    print(f"⚠️  Método 1 falló: {e1}")
    print("🔄 Intentando método alternativo (conversión directa)...")
    
    try:
        # Método 2: Conversión directa desde Keras (puede fallar en algunas versiones)
        converter = tf.lite.TFLiteConverter.from_keras_model(model)
        tflite_model = converter.convert()
        print("✅ Conversión exitosa (método directo)")
    except Exception as e2:
        print(f"⚠️  Método 2 también falló: {e2}")
        print("🔄 Intentando método 3 (SavedModel con workaround)...")
        
        # Método 3: Guardar como .keras y convertir
        import tempfile
        import os
        import shutil
        
        temp_dir = tempfile.mkdtemp()
        keras_path = os.path.join(temp_dir, "model.keras")
        
        try:
            # Guardar como .keras (formato nativo de Keras 3)
            model.save(keras_path)
            
            # Cargar y convertir
            loaded_model = tf.keras.models.load_model(keras_path)
            
            @tf.function
            def loaded_model_func(x):
                return loaded_model(x)
            
            concrete_func = loaded_model_func.get_concrete_function(
                tf.TensorSpec(shape=[None, MAX_LENGTH], dtype=tf.int32)
            )
            
            converter = tf.lite.TFLiteConverter.from_concrete_functions([concrete_func])
            tflite_model = converter.convert()
            
            print("✅ Conversión exitosa (método 3)")
        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)

with open('appkardex_chatbot.tflite', 'wb') as f:
    f.write(tflite_model)

print("✅ Modelo TFLite guardado: appkardex_chatbot.tflite")

# ============================================
# GUARDAR TOKENIZER
# ============================================

print("\n💾 Guardando tokenizer...")

# Guardar como pickle
with open('appkardex_tokenizer.pkl', 'wb') as f:
    pickle.dump(tokenizer, f)

# Guardar como JSON (para Android)
tokenizer_json = {"word_index": tokenizer.word_index}
with open('appkardex_tokenizer.json', 'w', encoding='utf-8') as f:
    json.dump(tokenizer_json, f, ensure_ascii=False, indent=2)

print("✅ Tokenizer guardado")

# ============================================
# GUARDAR METADATOS
# ============================================

print("\n📄 Guardando metadatos...")

# Crear mapeo id_to_category
id_to_category = {str(i): cat for i, cat in enumerate(label_encoder.classes_)}

# Respuestas básicas por categoría
respuestas_variadas = {
    "calificaciones": [
        "Para ver tus calificaciones, ve al panel de alumno y selecciona la materia que deseas consultar.",
        "Las calificaciones están disponibles en tu panel de alumno. Puedes verlas por materia y período.",
        "Puedes consultar tus calificaciones desde el menú principal del panel de alumno."
    ],
    "estados_usuario": [
        "Tu estado de usuario se muestra en tu perfil. Puedes verificar si estás activo o inactivo.",
        "El estado de usuario indica si tu cuenta está activa. Revisa tu perfil para más detalles."
    ],
    "panel_maestro": [
        "El panel de maestro te permite gestionar calificaciones, ver alumnos y generar reportes.",
        "Desde el panel de maestro puedes administrar las calificaciones de tus alumnos y generar PDFs."
    ],
    "pdf": [
        "Puedes generar un PDF de tu kardex desde el panel de alumno, seleccionando la opción 'Generar PDF'.",
        "Para crear un PDF, ve a tu panel y busca la opción de exportar o generar documento."
    ],
    "problemas_login": [
        "Si tienes problemas para iniciar sesión, verifica tu correo y contraseña. Si persiste, contacta al administrador.",
        "Para problemas de login, asegúrate de usar las credenciales correctas. Si olvidaste tu contraseña, usa la opción de recuperación."
    ],
    "promedios": [
        "Tus promedios se calculan automáticamente y se muestran en tu panel de alumno.",
        "Puedes ver tus promedios por materia y general en tu panel de alumno."
    ],
    "registro_alumno": [
        "Para registrarte como alumno, necesitas un código de registro proporcionado por tu institución.",
        "El registro de alumno requiere un código de acceso. Contacta a tu administrador si no lo tienes."
    ],
    "registro_maestro": [
        "El registro de maestro debe ser aprobado por un administrador. Contacta con el administrador del sistema.",
        "Para registrarte como maestro, necesitas solicitar acceso al administrador del sistema."
    ]
}

metadata = {
    "vocab_size": VOCAB_SIZE,
    "max_length": MAX_LENGTH,
    "categories": list(label_encoder.classes_),
    "category_to_id": {cat: int(id) for id, cat in enumerate(label_encoder.classes_)},
    "id_to_category": id_to_category,
    "respuestas_variadas": respuestas_variadas
}

with open('appkardex_model_info.json', 'w', encoding='utf-8') as f:
    json.dump(metadata, f, ensure_ascii=False, indent=2)

print("✅ Metadatos guardados: appkardex_model_info.json")

# ============================================
# RESUMEN
# ============================================

print("\n" + "=" * 60)
print("✅ MODELO SIMPLE GENERADO EXITOSAMENTE")
print("=" * 60)
print(f"\n📁 Archivos generados:")
print(f"   1. appkardex_chatbot.tflite")
print(f"   2. appkardex_tokenizer.pkl")
print(f"   3. appkardex_tokenizer.json")
print(f"   4. appkardex_model_info.json")
print(f"\n📊 Métricas:")
print(f"   Accuracy: {val_acc:.4f} ({val_acc*100:.2f}%)")
print(f"\n💡 Próximos pasos:")
print(f"   1. Copia los archivos a app/src/main/assets/")
print(f"   2. Recompila la app Android")
print(f"   3. ¡Listo! El modelo es 100% compatible")
print("\n" + "=" * 60)

