# Chatbot de AppKardex - Documentación Técnica

## 📋 Índice
1. [Descripción General](#descripción-general)
2. [Ubicación en la Aplicación](#ubicación-en-la-aplicación)
3. [Tecnologías Utilizadas](#tecnologías-utilizadas)
4. [Arquitectura e Implementación](#arquitectura-e-implementación)
5. [Funcionamiento del Modelo](#funcionamiento-del-modelo)
6. [Flujo de Procesamiento](#flujo-de-procesamiento)
7. [Categorías y Respuestas](#categorías-y-respuestas)
8. [Archivos del Modelo](#archivos-del-modelo)

---

## 📱 Descripción General

El chatbot de AppKardex es un asistente virtual inteligente implementado mediante **Machine Learning** que ayuda a los usuarios (alumnos, maestros y administradores) a resolver dudas sobre el funcionamiento de la aplicación. Utiliza un modelo de **red neuronal** entrenado con TensorFlow y convertido a **TensorFlow Lite** para ejecutarse directamente en dispositivos Android sin necesidad de conexión a internet.

### Características Principales
- ✅ **Funcionamiento offline**: No requiere conexión a internet
- ✅ **Respuestas instantáneas**: Procesamiento local en el dispositivo
- ✅ **Interfaz intuitiva**: Chat similar a aplicaciones de mensajería
- ✅ **Múltiples categorías**: 8 categorías de preguntas diferentes
- ✅ **Respuestas variadas**: El bot puede dar diferentes respuestas para la misma categoría

---

## 🎯 Ubicación en la Aplicación

El chatbot está disponible en **todos los paneles principales** de la aplicación mediante un **botón flotante (FAB)** ubicado en la esquina inferior derecha de la pantalla.

### 1. Panel de Alumno (`AlumnoPanelActivity`)
- **Ubicación**: Esquina inferior derecha
- **Acceso**: Botón flotante con icono de chat
- **Funcionalidad**: El alumno puede preguntar sobre:
  - Cómo ver sus calificaciones
  - Cómo generar PDFs
  - Consultar promedios
  - Problemas de login
  - Proceso de registro

**Archivo**: `app/src/main/res/layout/activity_alumno_panel.xml`
```xml
<com.google.android.material.floatingactionbutton.FloatingActionButton
    android:id="@+id/fabChat"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="bottom|end"
    android:layout_margin="16dp"
    android:src="@drawable/ic_chat"
    app:backgroundTint="@color/primary"
    app:tint="@color/white" />
```

### 2. Panel de Maestro (`MaestroPanelActivity`)
- **Ubicación**: Esquina inferior derecha
- **Acceso**: Botón flotante con icono de chat
- **Funcionalidad**: El maestro puede consultar sobre:
  - Funciones del panel de maestro
  - Gestión de calificaciones
  - Generación de reportes
  - Problemas de acceso

**Archivo**: `app/src/main/res/layout/activity_maestro_panel.xml`
```xml
<com.google.android.material.floatingactionbutton.FloatingActionButton
    android:id="@+id/fabChat"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_gravity="bottom|end"
    android:layout_margin="16dp"
    android:src="@drawable/ic_chat"
    app:backgroundTint="@color/primary"
    app:tint="@color/white" />
```

### 3. Panel de Administrador (`AdminPanelActivity`)
- **Ubicación**: Esquina inferior derecha
- **Acceso**: Botón flotante con icono de chat
- **Funcionalidad**: El administrador puede preguntar sobre:
  - Gestión de usuarios
  - Estados de usuario
  - Procesos de registro
  - Funcionalidades administrativas

**Archivo**: `app/src/main/res/layout/activity_admin_panel.xml`
```xml
<com.google.android.material.floatingactionbutton.FloatingActionButton
    android:id="@+id/fabChat"
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:layout_margin="16dp"
    android:src="@drawable/ic_chat"
    app:backgroundTint="@color/primary"
    app:tint="@color/white"
    app:layout_constraintBottom_toBottomOf="parent"
    app:layout_constraintEnd_toEndOf="parent" />
```

### Navegación al Chat
Al hacer clic en el botón flotante, se abre la actividad `ChatActivity` que contiene la interfaz completa del chatbot:

```java
fabChat.setOnClickListener(v -> {
    Intent chatIntent = new Intent(AlumnoPanelActivity.this, ChatActivity.class);
    startActivity(chatIntent);
});
```

---

## 🛠️ Tecnologías Utilizadas

### 1. **TensorFlow Lite 2.16.1**
- **Propósito**: Framework de Machine Learning para dispositivos móviles
- **Versión**: `2.16.1`
- **Uso**: Ejecución del modelo de red neuronal en el dispositivo Android
- **Dependencia**:
```gradle
implementation libs.tensorflow.lite
implementation 'org.tensorflow:tensorflow-lite-select-tf-ops:2.16.1'
```

### 2. **TensorFlow Lite SELECT_TF_OPS**
- **Propósito**: Soporte para operaciones avanzadas de TensorFlow (como LSTM)
- **Versión**: `2.16.1`
- **Uso**: Permite ejecutar modelos con capas LSTM que requieren operaciones adicionales

### 3. **Android SDK**
- **Mínimo**: API 24 (Android 7.0)
- **Target**: API 34 (Android 14)
- **Compilación**: Java 8

### 4. **Componentes de Android**
- **RecyclerView**: Para mostrar la lista de mensajes del chat
- **FloatingActionButton (FAB)**: Botón flotante para acceder al chat
- **Material Design**: Componentes de Material Design para la UI
- **JSON**: Para almacenar metadatos del modelo y tokenizer

### 5. **Arquitectura del Modelo**
- **Tipo**: Red Neuronal con Embedding + LSTM/GlobalMaxPooling + Dense
- **Entrenamiento**: TensorFlow 2.16.1 en Google Colab
- **Formato de salida**: TensorFlow Lite (`.tflite`)

---

## 🏗️ Arquitectura e Implementación

### Estructura de Clases

#### 1. **ChatActivity.java**
**Responsabilidad**: Interfaz de usuario del chat

**Componentes principales**:
- `RecyclerView`: Lista de mensajes
- `EditText`: Campo de entrada de texto
- `Button`: Botón para enviar mensajes
- `MessageAdapter`: Adaptador para mostrar mensajes
- `ChatbotModelHelper`: Helper para procesar mensajes con el modelo

**Flujo**:
1. Inicializa la UI del chat
2. Carga el modelo en un hilo separado (para no bloquear la UI)
3. Muestra mensaje de bienvenida
4. Procesa mensajes del usuario en hilos separados
5. Muestra respuestas del bot

**Archivo**: `app/src/main/java/com/mhrc/appkardex/ChatActivity.java`

#### 2. **ChatbotModelHelper.java**
**Responsabilidad**: Gestión del modelo de Machine Learning

**Funciones principales**:
- `loadModel()`: Carga el modelo TFLite desde assets
- `loadModelInfo()`: Carga metadatos del modelo (categorías, respuestas)
- `loadTokenizer()`: Carga el tokenizer desde JSON
- `preprocessText()`: Convierte texto a tokens numéricos
- `processMessage()`: Procesa un mensaje y genera respuesta
- `softmax()`: Aplica función softmax a las probabilidades
- `argmax()`: Obtiene la categoría con mayor probabilidad
- `generateResponse()`: Genera respuesta basada en la categoría predicha

**Archivo**: `app/src/main/java/com/mhrc/appkardex/ChatbotModelHelper.java`

#### 3. **MessageAdapter.java**
**Responsabilidad**: Adaptador para mostrar mensajes en el RecyclerView

**Características**:
- Diferencia visual entre mensajes del usuario y del bot
- Mensajes del usuario: fondo azul, texto blanco, alineados a la derecha
- Mensajes del bot: fondo gris, texto negro, alineados a la izquierda

**Archivo**: `app/src/main/java/com/mhrc/appkardex/MessageAdapter.java`

### Flujo de Inicialización

```
1. Usuario hace clic en FAB
   ↓
2. Se abre ChatActivity
   ↓
3. onCreate() inicializa la UI
   ↓
4. Hilo separado: initializeChatbot()
   ↓
5. ChatbotModelHelper carga:
   - Modelo TFLite (appkardex_chatbot.tflite)
   - Metadatos (appkardex_model_info.json)
   - Tokenizer (appkardex_tokenizer.json)
   ↓
6. Mensaje de bienvenida mostrado
   ↓
7. Chat listo para recibir mensajes
```

### Flujo de Procesamiento de Mensajes

```
1. Usuario escribe mensaje y presiona "Enviar"
   ↓
2. Mensaje agregado al RecyclerView
   ↓
3. Indicador "Escribiendo..." mostrado
   ↓
4. Hilo separado: processMessage()
   ↓
5. Preprocesamiento:
   - Limpieza de texto (minúsculas, sin caracteres especiales)
   - Tokenización (conversión a números)
   - Padding/truncamiento a maxLength
   ↓
6. Inferencia del modelo:
   - Input: array de enteros [1 x maxLength]
   - Output: probabilidades [1 x num_categories]
   ↓
7. Postprocesamiento:
   - Aplicar softmax
   - Obtener categoría con argmax
   - Seleccionar respuesta variada
   ↓
8. Respuesta mostrada en UI
```

---

## 🧠 Funcionamiento del Modelo

### Arquitectura de la Red Neuronal

El modelo utiliza una arquitectura de **clasificación de texto** con las siguientes capas:

1. **Embedding Layer**
   - Convierte tokens (números) a vectores densos
   - Vocabulario: 1000 palabras
   - Dimensión de embedding: configurable

2. **LSTM Layer** (o GlobalMaxPooling1D como alternativa)
   - **LSTM**: Procesa secuencias de texto, captura contexto temporal
   - **GlobalMaxPooling1D**: Alternativa más simple y compatible con TFLite

3. **Dense Layers**
   - Capas completamente conectadas
   - Función de activación: ReLU (intermedias) y Softmax (salida)

4. **Output Layer**
   - 8 categorías de salida
   - Softmax para probabilidades

### Proceso de Entrenamiento

El modelo fue entrenado en **Google Colab** con:
- **TensorFlow**: 2.16.1
- **Python**: 3.10
- **Datos**: `datos_entrenamiento_expandidos.json`
- **Epochs**: Configurable (típicamente 50-100)
- **Optimizador**: Adam
- **Loss**: Sparse Categorical Crossentropy

### Conversión a TensorFlow Lite

El modelo entrenado se convierte a formato `.tflite` para:
- Reducir tamaño del modelo
- Optimizar para dispositivos móviles
- Permitir ejecución offline
- Mejorar rendimiento en Android

---

## 📊 Flujo de Procesamiento

### 1. Preprocesamiento de Texto

```java
private int[][] preprocessText(String text) {
    // 1. Limpieza
    text = text.toLowerCase();
    text = text.replaceAll("[^\\w\\s]", " ");
    text = text.replaceAll("\\s+", " ").trim();
    
    // 2. Tokenización
    String[] words = text.split("\\s+");
    List<Integer> tokens = new ArrayList<>();
    for (String word : words) {
        Integer token = vocabulary.get(word);
        if (token == null) {
            token = vocabulary.getOrDefault("<OOV>", 1); // Out-of-vocabulary
        }
        tokens.add(token);
    }
    
    // 3. Padding/Truncamiento
    int[][] result = new int[1][maxLength];
    for (int i = 0; i < maxLength; i++) {
        if (i < tokens.size()) {
            result[0][i] = tokens.get(i);
        } else {
            result[0][i] = 0; // Padding
        }
    }
    return result;
}
```

### 2. Inferencia del Modelo

```java
// Input: int[1][maxLength] - tokens del mensaje
int[][] inputData = preprocessText(userMessage);

// Output: float[1][num_categories] - probabilidades
float[][] outputBuffer = new float[1][getOutputSize()];
tflite.run(inputData, outputBuffer);
```

### 3. Postprocesamiento

```java
// Aplicar softmax para obtener probabilidades normalizadas
float[] probabilities = softmax(outputBuffer[0]);

// Obtener categoría con mayor probabilidad
int predictedClassId = argmax(probabilities);
String category = idToCategory.get(predictedClassId);

// Generar respuesta
String response = generateResponse(category, confidence);
```

### 4. Generación de Respuesta

```java
private String generateResponse(String category, float confidence) {
    // Si hay respuestas variadas, seleccionar una aleatoria
    if (respuestasVariadas.containsKey(category)) {
        List<String> respuestas = respuestasVariadas.get(category);
        Random random = new Random();
        return respuestas.get(random.nextInt(respuestas.size()));
    }
    
    // Respuesta genérica por defecto
    return "Entiendo que preguntas sobre " + category + ". ¿Puedes ser más específico?";
}
```

---

## 📝 Categorías y Respuestas

El chatbot puede responder a **8 categorías** diferentes:

### 1. **calificaciones**
- Preguntas sobre cómo ver calificaciones, notas parciales, etc.
- Ejemplos: "¿Cómo veo mis calificaciones?", "Ver notas", "Calificaciones p1"

### 2. **promedios**
- Preguntas sobre cálculo de promedios, promedios finales, etc.
- Ejemplos: "¿Cómo se calcula el promedio?", "Promedio final", "Promedio para aprobar"

### 3. **pdf**
- Preguntas sobre generación de PDFs, exportar kardex, etc.
- Ejemplos: "¿Cómo genero un PDF?", "Exportar kardex", "Crear documento PDF"

### 4. **problemas_login**
- Preguntas sobre problemas de acceso, recuperación de contraseña, etc.
- Ejemplos: "Tengo problemas para iniciar sesión", "Olvidé mi contraseña", "Error de login"

### 5. **registro_alumno**
- Preguntas sobre cómo registrarse como alumno, inscripción, etc.
- Ejemplos: "¿Cómo me registro como alumno?", "Inscribirme como estudiante", "Nuevo alumno"

### 6. **registro_maestro**
- Preguntas sobre registro de maestros, acceso docente, etc.
- Ejemplos: "¿Cómo me registro como maestro?", "Inscribirme como maestro", "Registro docente"

### 7. **panel_maestro**
- Preguntas sobre funciones del panel de maestro, gestión de calificaciones, etc.
- Ejemplos: "¿Qué puedo hacer en el panel de maestro?", "Gestionar calificaciones", "Generar reportes"

### 8. **estados_usuario**
- Preguntas sobre estado de usuario, cuenta activa/inactiva, etc.
- Ejemplos: "¿Cuál es mi estado de usuario?", "Usuario activo", "Verificar estado"

### Respuestas Variadas

Cada categoría puede tener múltiples respuestas que se seleccionan aleatoriamente para hacer la conversación más natural:

```json
{
  "respuestas_variadas": {
    "calificaciones": [
      "Para ver tus calificaciones, ve al panel de alumno y selecciona la materia que deseas consultar.",
      "Las calificaciones están disponibles en tu panel de alumno. Puedes verlas por materia y período.",
      "Puedes consultar tus calificaciones desde el menú principal del panel de alumno."
    ]
  }
}
```

---

## 📦 Archivos del Modelo

Los archivos del modelo se encuentran en `app/src/main/assets/`:

### 1. **appkardex_chatbot.tflite**
- **Tipo**: Modelo TensorFlow Lite
- **Tamaño**: Variable (depende del modelo entrenado)
- **Uso**: Ejecución de inferencia en el dispositivo
- **Carga**: Mediante `MappedByteBuffer` para eficiencia de memoria

### 2. **appkardex_model_info.json**
- **Tipo**: Metadatos del modelo en formato JSON
- **Contenido**:
  - `vocab_size`: Tamaño del vocabulario (1000)
  - `max_length`: Longitud máxima de secuencia (20)
  - `categories`: Lista de categorías
  - `category_to_id`: Mapeo de categoría a ID
  - `id_to_category`: Mapeo de ID a categoría
  - `respuestas_variadas`: Respuestas para cada categoría

**Ejemplo**:
```json
{
  "vocab_size": 1000,
  "max_length": 20,
  "categories": ["calificaciones", "promedios", "pdf", ...],
  "id_to_category": {
    "0": "calificaciones",
    "1": "promedios",
    ...
  },
  "respuestas_variadas": {
    "calificaciones": ["Respuesta 1", "Respuesta 2", ...]
  }
}
```

### 3. **appkardex_tokenizer.json**
- **Tipo**: Tokenizer en formato JSON
- **Contenido**: `word_index` - mapeo de palabras a números
- **Uso**: Convertir texto a tokens numéricos

**Ejemplo**:
```json
{
  "word_index": {
    "como": 2,
    "veo": 3,
    "mis": 4,
    "calificaciones": 5,
    ...
  }
}
```

### Carga de Archivos

```java
// Cargar modelo TFLite
MappedByteBuffer modelBuffer = loadModelFile("appkardex_chatbot.tflite");
tflite = new Interpreter(modelBuffer, options);

// Cargar metadatos
InputStream is = context.getAssets().open("appkardex_model_info.json");
JSONObject json = new JSONObject(loadJSONFromAsset(is));

// Cargar tokenizer
InputStream tokenizerIs = context.getAssets().open("appkardex_tokenizer.json");
JSONObject tokenizerJson = new JSONObject(loadJSONFromAsset(tokenizerIs));
```

---

## 🔧 Configuración Técnica

### Dependencias en build.gradle

```gradle
dependencies {
    // TensorFlow Lite
    implementation libs.tensorflow.lite
    implementation 'org.tensorflow:tensorflow-lite-select-tf-ops:2.16.1'
    
    // AndroidX
    implementation libs.androidx.recyclerview
    implementation libs.google.android.material
}
```

### Configuración de Compilación

```gradle
android {
    compileSdk 34
    
    defaultConfig {
        minSdk 24
        targetSdk 34
        
        // Compatibilidad con dispositivos de 16 KB
        ndk {
            abiFilters 'armeabi-v7a', 'arm64-v8a', 'x86', 'x86_64'
        }
    }
    
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_1_8
        targetCompatibility JavaVersion.VERSION_1_8
    }
    
    packagingOptions {
        jniLibs {
            useLegacyPackaging = true
        }
    }
}
```

---

## 🎨 Interfaz de Usuario

### Layout del Chat (`activity_chat.xml`)

- **RecyclerView**: Lista de mensajes con scroll automático
- **EditText**: Campo de entrada con soporte para múltiples líneas
- **Button**: Botón de envío con estilo Material Design
- **MaterialCardView**: Tarjetas para cada mensaje

### Diseño Visual

- **Mensajes del usuario**:
  - Fondo: Color primario (azul)
  - Texto: Blanco
  - Alineación: Derecha
  
- **Mensajes del bot**:
  - Fondo: Gris claro
  - Texto: Negro
  - Alineación: Izquierda

### Características de UX

- ✅ Indicador "Escribiendo..." mientras procesa
- ✅ Scroll automático al nuevo mensaje
- ✅ Envío con Enter (teclado)
- ✅ Botón deshabilitado durante procesamiento
- ✅ Mensaje de bienvenida al abrir el chat

---

## 🚀 Rendimiento y Optimizaciones

### Optimizaciones Implementadas

1. **Carga Asíncrona**: El modelo se carga en un hilo separado para no bloquear la UI
2. **Procesamiento en Background**: Los mensajes se procesan en hilos separados
3. **MappedByteBuffer**: El modelo se carga en memoria de forma eficiente
4. **Thread Pool**: Uso de múltiples hilos para procesamiento paralelo
5. **RecyclerView**: Lista eficiente para mostrar mensajes

### Limitaciones

- El modelo funciona mejor con preguntas relacionadas a las 8 categorías entrenadas
- Preguntas fuera del contexto pueden generar respuestas genéricas
- El tamaño del modelo está limitado por el espacio en assets

---

## 📚 Recursos Adicionales

### Archivos de Entrenamiento

- `modelo.py`: Script de entrenamiento en Colab (con LSTM)
- `modelo_simple.py`: Script simplificado (con GlobalMaxPooling1D)
- `datos_entrenamiento_expandidos.json`: Dataset de entrenamiento
- `export_tokenizer_to_json.py`: Script para exportar tokenizer a JSON

### Documentación

- `INSTRUCCIONES_REGENERAR_MODELO.md`: Guía para regenerar el modelo
- `MEJORAS_MODELO_CHATBOT.md`: Recomendaciones para mejorar el modelo

---

## 🔍 Debugging y Logs

El chatbot utiliza `Log.d()` y `Log.e()` para debugging:

- **TAG**: `ChatbotModelHelper` y `ChatActivity`
- **Logs importantes**:
  - Carga del modelo
  - Procesamiento de mensajes
  - Categorías predichas
  - Errores de carga o procesamiento

**Ver logs en Android Studio**:
```
Logcat → Filtrar por "ChatbotModelHelper" o "ChatActivity"
```

---

## ✅ Conclusión

El chatbot de AppKardex es una implementación completa de Machine Learning en Android que permite a los usuarios obtener ayuda instantánea sobre el funcionamiento de la aplicación sin necesidad de conexión a internet. Utiliza tecnologías modernas como TensorFlow Lite y Material Design para proporcionar una experiencia de usuario fluida y profesional.

---

**Versión del Documento**: 1.0  
**Última Actualización**: Noviembre 2025  
**Autor**: Sistema de Documentación AppKardex

