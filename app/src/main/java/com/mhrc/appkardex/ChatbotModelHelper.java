package com.mhrc.appkardex;

import android.content.Context;
import android.util.Log;
import org.json.JSONArray;
import org.json.JSONObject;
import org.tensorflow.lite.Interpreter;
import java.io.BufferedReader;
import java.io.FileInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.MappedByteBuffer;
import java.nio.channels.FileChannel;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Random;

public class ChatbotModelHelper {

	private static final String TAG = "ChatbotModelHelper";
	private static final String MODEL_FILE = "appkardex_chatbot.tflite";
	private static final String MODEL_INFO_FILE = "appkardex_model_info.json";
	private static final String TOKENIZER_FILE = "appkardex_tokenizer.json";

	private Interpreter tflite;
	private final Context context;
	private final Map<String, Integer> vocabulary;
	private Map<Integer, String> idToCategory;
	private Map<String, List<String>> respuestasVariadas;
	private int maxLength;
	private int num_categories;

	public ChatbotModelHelper(Context context) {
		this.context = context;
		this.vocabulary = new HashMap<>();
		this.idToCategory = new HashMap<>();
		this.respuestasVariadas = new HashMap<>();
		this.maxLength = 20; // Valor por defecto
		this.num_categories = 8; // Valor por defecto
	}

	public boolean loadModel() {
		Log.d(TAG, "=== Iniciando carga del modelo ===");
		
		// Verificar archivos disponibles en assets (solo para debug)
		try {
			String[] assetFiles = context.getAssets().list("");
			Log.d(TAG, "Archivos en assets (" + assetFiles.length + "):");
			for (String file : assetFiles) {
				if (file.contains("appkardex") || file.contains("model") || file.contains("tokenizer")) {
					Log.d(TAG, "  - " + file);
				}
			}
		} catch (Exception e) {
			Log.w(TAG, "No se pudieron listar archivos de assets", e);
		}
		
		try {
			// Cargar metadatos del modelo
			Log.d(TAG, "Paso 1: Cargando metadatos del modelo...");
			if (!loadModelInfo()) {
				Log.e(TAG, "Error al cargar metadatos del modelo");
				return false;
			}
			Log.d(TAG, "✓ Metadatos cargados correctamente");

			// Cargar tokenizer
			Log.d(TAG, "Paso 2: Cargando tokenizer...");
			if (!loadTokenizer()) {
				Log.w(TAG, "No se pudo cargar tokenizer, usando tokenización básica");
			} else {
				Log.d(TAG, "✓ Tokenizer cargado correctamente");
			}

			// Cargar modelo TFLite
			try {
				Log.d(TAG, "Intentando cargar modelo desde: " + MODEL_FILE);
				MappedByteBuffer modelBuffer = loadModelFile(MODEL_FILE);
				Log.d(TAG, "Buffer del modelo cargado, tamaño: " + modelBuffer.capacity());
				
				Interpreter.Options options = new Interpreter.Options();
				options.setNumThreads(4);
				// Intentar usar GPU delegate si está disponible (puede ayudar con compatibilidad)
				try {
					// Usar NNAPI si está disponible para mejor compatibilidad
					options.setUseNNAPI(false); // Deshabilitar NNAPI por ahora
				} catch (Exception e) {
					Log.w(TAG, "NNAPI no disponible", e);
				}
				
				Log.d(TAG, "Creando Interpreter...");
				tflite = new Interpreter(modelBuffer, options);
				Log.d(TAG, "Modelo TFLite cargado exitosamente");
				
				// Verificar que el modelo tenga el tamaño correcto
				int[] inputShape = tflite.getInputTensor(0).shape();
				int[] outputShape = tflite.getOutputTensor(0).shape();
				Log.d(TAG, "Input shape: " + java.util.Arrays.toString(inputShape));
				Log.d(TAG, "Output shape: " + java.util.Arrays.toString(outputShape));
				Log.d(TAG, "Output size esperado: " + num_categories);
				
			} catch (IllegalArgumentException e) {
				Log.e(TAG, "Error de compatibilidad del modelo TFLite", e);
				Log.e(TAG, "Mensaje: " + e.getMessage());
				e.printStackTrace();
				Log.e(TAG, "El modelo puede requerir una versión más nueva de TensorFlow Lite", e);
				return false;
			} catch (java.io.FileNotFoundException e) {
				Log.e(TAG, "Archivo del modelo no encontrado: " + MODEL_FILE, e);
				Log.e(TAG, "Verifica que el archivo esté en app/src/main/assets/");
				return false;
			} catch (Exception e) {
				Log.e(TAG, "Error al cargar modelo TFLite", e);
				Log.e(TAG, "Tipo de error: " + e.getClass().getName());
				Log.e(TAG, "Mensaje: " + e.getMessage());
				e.printStackTrace();
				return false;
			}

			Log.d(TAG, "=== Modelo cargado exitosamente ===");
			Log.d(TAG, "Categorías cargadas: " + idToCategory.size());
			Log.d(TAG, "Max length: " + maxLength);
			Log.d(TAG, "Número de categorías: " + num_categories);
			Log.d(TAG, "Respuestas variadas: " + respuestasVariadas.size() + " categorías");
			return true;
		} catch (Exception e) {
			Log.e(TAG, "Error general al cargar el modelo", e);
			e.printStackTrace();
			return false;
		}
	}

	private MappedByteBuffer loadModelFile(String modelPath) throws IOException {
		android.content.res.AssetFileDescriptor fileDescriptor = 
			context.getAssets().openFd(modelPath);
		FileInputStream inputStream = new FileInputStream(fileDescriptor.getFileDescriptor());
		FileChannel fileChannel = inputStream.getChannel();
		long startOffset = fileDescriptor.getStartOffset();
		long declaredLength = fileDescriptor.getDeclaredLength();
		return fileChannel.map(FileChannel.MapMode.READ_ONLY, startOffset, declaredLength);
	}

	private boolean loadModelInfo() {
		try {
			InputStream is = context.getAssets().open(MODEL_INFO_FILE);
			BufferedReader reader = new BufferedReader(new InputStreamReader(is, "UTF-8"));
			StringBuilder sb = new StringBuilder();
			String line;
			while ((line = reader.readLine()) != null) {
				sb.append(line);
			}
			reader.close();
			is.close();

			JSONObject json;
			try {
				json = new JSONObject(sb.toString());
			} catch (Exception e) {
				Log.e(TAG, "Error al parsear JSON de metadatos", e);
				return false;
			}

			// Cargar id_to_category
			JSONObject idToCategoryObj = json.getJSONObject("id_to_category");
			java.util.Iterator<String> keys = idToCategoryObj.keys();
			while (keys.hasNext()) {
				String key = keys.next();
				idToCategory.put(Integer.parseInt(key), idToCategoryObj.getString(key));
			}

			// Cargar respuestas_variadas
			if (json.has("respuestas_variadas")) {
				JSONObject respuestasObj = json.getJSONObject("respuestas_variadas");
				java.util.Iterator<String> categoriaKeys = respuestasObj.keys();
				while (categoriaKeys.hasNext()) {
					String categoria = categoriaKeys.next();
					JSONArray respuestasArray = respuestasObj.getJSONArray(categoria);
					List<String> respuestas = new ArrayList<>();
					for (int i = 0; i < respuestasArray.length(); i++) {
						respuestas.add(respuestasArray.getString(i));
					}
					respuestasVariadas.put(categoria, respuestas);
				}
				Log.d(TAG, "Respuestas variadas cargadas para " + respuestasVariadas.size() + " categorías");
			} else {
				Log.w(TAG, "No se encontró 'respuestas_variadas' en el JSON, se usarán respuestas genéricas");
				// Agregar respuestas genéricas por defecto para cada categoría
				for (String categoria : idToCategory.values()) {
					List<String> respuestasGenericas = new ArrayList<>();
					respuestasGenericas.add("Entiendo que preguntas sobre " + categoria + ". ¿Puedes ser más específico?");
					respuestasVariadas.put(categoria, respuestasGenericas);
				}
			}

			// Cargar max_length
			if (json.has("max_length")) {
				maxLength = json.getInt("max_length");
			}
			
			// Guardar número de categorías
			num_categories = idToCategory.size();

			Log.d(TAG, "Metadatos cargados: max_length=" + maxLength + ", categorías=" + idToCategory.size());
			Log.d(TAG, "Categorías: " + idToCategory.values());
			return true;
		} catch (Exception e) {
			Log.e(TAG, "Error al cargar metadatos", e);
			return false;
		}
	}

	private boolean loadTokenizer() {
		try {
			InputStream is = context.getAssets().open(TOKENIZER_FILE);
			BufferedReader reader = new BufferedReader(new InputStreamReader(is, "UTF-8"));
			StringBuilder sb = new StringBuilder();
			String line;
			while ((line = reader.readLine()) != null) {
				sb.append(line);
			}
			reader.close();
			is.close();

			JSONObject json;
			try {
				json = new JSONObject(sb.toString());
			} catch (Exception e) {
				Log.e(TAG, "Error al parsear JSON del tokenizer", e);
				return false;
			}
			
			// Cargar word_index del tokenizer
			if (json.has("word_index")) {
				JSONObject wordIndex = json.getJSONObject("word_index");
				java.util.Iterator<String> wordKeys = wordIndex.keys();
				while (wordKeys.hasNext()) {
					String word = wordKeys.next();
					vocabulary.put(word, wordIndex.getInt(word));
				}
				Log.d(TAG, "Tokenizer cargado: " + vocabulary.size() + " palabras");
				return true;
			}
			return false;
		} catch (java.io.FileNotFoundException e) {
			Log.w(TAG, "Archivo tokenizer no encontrado", e);
			return false;
		} catch (Exception e) {
			Log.e(TAG, "Error al cargar tokenizer JSON", e);
			e.printStackTrace();
			return false;
		}
	}

	public String processMessage(String userMessage) {
		if (tflite == null) {
			Log.e(TAG, "Modelo no cargado - tflite es null");
			return "Lo siento, el modelo no está disponible en este momento.";
		}
		
		if (idToCategory == null || idToCategory.isEmpty()) {
			Log.e(TAG, "Categorías no cargadas");
			return "Lo siento, el modelo no está completamente inicializado.";
		}
		
		Log.d(TAG, "Procesando mensaje: " + userMessage);

		try {
			// 1. Preprocesar y tokenizar texto
			int[][] inputData = preprocessText(userMessage);
			
			// 2. Ejecutar inferencia
			float[][] outputBuffer = new float[1][getOutputSize()];
			tflite.run(inputData, outputBuffer);
			
			// 3. Aplicar softmax
			float[] probabilities = softmax(outputBuffer[0]);
			
			// 4. Obtener categoría predicha
			int predictedClassId = argmax(probabilities);
			float confidence = probabilities[predictedClassId];
			
			String category = idToCategory.getOrDefault(predictedClassId, "no_entendido");
			
			Log.d(TAG, "Categoría predicha: " + category + " (confianza: " + confidence + ")");
			
			// 5. Generar respuesta
			String response = generateResponse(category, confidence);
			
			return response;
		} catch (Exception e) {
			Log.e(TAG, "Error al procesar mensaje", e);
			return "Lo siento, hubo un error al procesar tu mensaje.";
		}
	}

	private int[][] preprocessText(String text) {
		// Limpiar y normalizar texto
		text = text.toLowerCase();
		text = text.replaceAll("[^\\w\\s]", " ");
		text = text.replaceAll("\\s+", " ").trim();

		// Tokenizar
		String[] words = text.split("\\s+");
		List<Integer> tokens = new ArrayList<>();

		for (String word : words) {
			if (word.isEmpty()) continue;
			Integer token = vocabulary.get(word);
			if (token == null) {
				token = vocabulary.getOrDefault("<OOV>", 1);
			}
			tokens.add(token);
		}

		// Padding/truncamiento - usar INT32 (enteros) en lugar de FLOAT32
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

	private float[] softmax(float[] logits) {
		float max = logits[0];
		for (float f : logits) {
			if (f > max) max = f;
		}

		float sum = 0.0f;
		float[] exp = new float[logits.length];
		for (int i = 0; i < logits.length; i++) {
			exp[i] = (float) Math.exp(logits[i] - max);
			sum += exp[i];
		}

		for (int i = 0; i < exp.length; i++) {
			exp[i] /= sum;
		}

		return exp;
	}

	private int argmax(float[] array) {
		int maxIndex = 0;
		float maxValue = array[0];
		for (int i = 1; i < array.length; i++) {
			if (array[i] > maxValue) {
				maxValue = array[i];
				maxIndex = i;
			}
		}
		return maxIndex;
	}

	private String generateResponse(String category, float confidence) {
		Log.d(TAG, "Generando respuesta para categoría: " + category + " (confianza: " + confidence + ")");
		
		// Si hay respuestas variadas para esta categoría, elegir una aleatoria
		if (respuestasVariadas.containsKey(category)) {
			List<String> respuestas = respuestasVariadas.get(category);
			if (!respuestas.isEmpty()) {
				Random random = new Random();
				String respuesta = respuestas.get(random.nextInt(respuestas.size()));
				Log.d(TAG, "Respuesta seleccionada: " + respuesta);
				return respuesta;
			}
		}

		// Respuesta genérica si no hay respuestas específicas
		String respuestaGenerica = "Entiendo que preguntas sobre " + category + ". ¿Puedes ser más específico?";
		Log.d(TAG, "Usando respuesta genérica: " + respuestaGenerica);
		return respuestaGenerica;
	}

	private int getOutputSize() {
		// Usar el número de categorías cargadas del JSON
		if (num_categories > 0) {
			return num_categories;
		}
		return Math.max(idToCategory.size(), 8);
	}

	public void close() {
		if (tflite != null) {
			tflite.close();
			tflite = null;
		}
	}
}
