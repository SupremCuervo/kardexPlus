"""
Script para exportar el tokenizer pickle a JSON para uso en Android
Ejecuta este script en Colab después de entrenar tu modelo
"""

import pickle
import json

# Cargar el tokenizer pickle
with open('appkardex_tokenizer.pkl', 'rb') as f:
    tokenizer = pickle.load(f)

# Extraer el word_index del tokenizer
word_index = tokenizer.word_index if hasattr(tokenizer, 'word_index') else {}

# Crear JSON con el word_index
tokenizer_json = {
    "word_index": word_index
}

# Guardar como JSON
with open('appkardex_tokenizer.json', 'w', encoding='utf-8') as f:
    json.dump(tokenizer_json, f, ensure_ascii=False, indent=2)

print("✅ Tokenizer exportado a appkardex_tokenizer.json")
print(f"📚 Vocabulario: {len(word_index)} palabras")

