INSTRUCCIONES PARA AGREGAR LOS ARCHIVOS DEL CHATBOT

1. Coloca estos 3 archivos en esta carpeta (app/src/main/assets/):
   - appkardex_chatbot.tflite (modelo TensorFlow Lite)
   - appkardex_model_info.json (metadatos del modelo)
   - appkardex_tokenizer.json (tokenizer en formato JSON)

2. Para crear appkardex_tokenizer.json desde el .pkl:
   - Ejecuta el script export_tokenizer_to_json.py en Colab
   - Este script convierte el tokenizer pickle a JSON
   - Copia el archivo JSON generado a esta carpeta

3. El archivo appkardex_model_info.json debe contener:
   - id_to_category: mapeo de IDs a nombres de categorías
   - respuestas_variadas: respuestas para cada categoría
   - max_length: longitud máxima de secuencia

NOTA: El pipeline completo es:
Usuario (texto) → Tokenización → Modelo TFLite → Softmax → Categoría → Respuesta (texto)

