package com.mhrc.appkardex;

import android.os.Bundle;
import android.text.TextUtils;
import android.view.View;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;
import androidx.appcompat.app.AlertDialog;
import androidx.appcompat.app.AppCompatActivity;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;
import java.util.ArrayList;
import java.util.List;

public class ChatActivity extends AppCompatActivity {

	private RecyclerView recyclerViewMessages;
	private EditText editTextMessage;
	private Button buttonSend;
	private MessageAdapter messageAdapter;
	private ChatbotModelHelper chatbotHelper;
	private List<MessageAdapter.Message> conversationHistory;

	@Override
	protected void onCreate(Bundle savedInstanceState) {
		super.onCreate(savedInstanceState);
		
		try {
			setContentView(R.layout.activity_chat);

			// Configurar toolbar
			if (getSupportActionBar() != null) {
				getSupportActionBar().setTitle("Chatbot");
				getSupportActionBar().setDisplayHomeAsUpEnabled(true);
			}

			initViews();
			setupRecyclerView();
			
			// Inicializar chatbot en un hilo separado para no bloquear la UI
			new Thread(() -> {
				initializeChatbot();
				runOnUiThread(() -> {
					// Mensaje de bienvenida después de inicializar
					addBotMessage("¡Hola! Soy el asistente virtual de AppKardex. ¿En qué puedo ayudarte?");
				});
			}).start();

			buttonSend.setOnClickListener(v -> sendMessage());
			
			// Permitir enviar con Enter
			editTextMessage.setOnKeyListener((v, keyCode, event) -> {
				if (event.getAction() == android.view.KeyEvent.ACTION_DOWN && 
					keyCode == android.view.KeyEvent.KEYCODE_ENTER) {
					sendMessage();
					return true;
				}
				return false;
			});
		} catch (Exception e) {
			android.util.Log.e("ChatActivity", "Error crítico en onCreate", e);
			e.printStackTrace();
			Toast.makeText(this, "Error al abrir el chat: " + e.getMessage(), Toast.LENGTH_LONG).show();
			finish();
		}
	}

	private void initViews() {
		recyclerViewMessages = findViewById(R.id.recyclerViewMessages);
		editTextMessage = findViewById(R.id.editTextMessage);
		buttonSend = findViewById(R.id.buttonSend);
		conversationHistory = new ArrayList<>();

		TextView tvHelp = findViewById(R.id.tvHelp);
		if (tvHelp != null) {
			tvHelp.setOnClickListener(v -> showHelpDialog());
		}
	}

	private void setupRecyclerView() {
		messageAdapter = new MessageAdapter();
		recyclerViewMessages.setLayoutManager(new LinearLayoutManager(this));
		recyclerViewMessages.setAdapter(messageAdapter);
	}

	private void initializeChatbot() {
		try {
			android.util.Log.d("ChatActivity", "Inicializando chatbot...");
			chatbotHelper = new ChatbotModelHelper(this);
			boolean modelLoaded = chatbotHelper.loadModel();
			
			runOnUiThread(() -> {
				if (!modelLoaded) {
					android.util.Log.e("ChatActivity", "El modelo no se cargó correctamente");
					Toast.makeText(ChatActivity.this, 
						"⚠️ El modelo no se pudo cargar. Revisa Logcat para más detalles.", 
						Toast.LENGTH_LONG).show();
				} else {
					android.util.Log.d("ChatActivity", "✓ Modelo cargado exitosamente");
				}
			});
		} catch (Exception e) {
			android.util.Log.e("ChatActivity", "Error al inicializar chatbot", e);
			e.printStackTrace();
			runOnUiThread(() -> {
				Toast.makeText(ChatActivity.this, 
					"Error al inicializar el chatbot: " + e.getMessage(), 
					Toast.LENGTH_LONG).show();
			});
		}
	}

	private void sendMessage() {
		String messageText = editTextMessage.getText().toString().trim();
		
		if (TextUtils.isEmpty(messageText)) {
			return;
		}

		// Agregar mensaje del usuario
		MessageAdapter.Message userMessage = new MessageAdapter.Message(messageText, true);
		messageAdapter.addMessage(userMessage);
		conversationHistory.add(userMessage);
		
		// Limpiar campo de entrada
		editTextMessage.setText("");
		
		// Deshabilitar botón mientras se procesa
		buttonSend.setEnabled(false);
		editTextMessage.setEnabled(false);
		
		// Mostrar indicador de "escribiendo..." (no se agrega al historial)
		MessageAdapter.Message typingMessage = new MessageAdapter.Message("Escribiendo...", false);
		messageAdapter.addMessage(typingMessage);
		recyclerViewMessages.smoothScrollToPosition(messageAdapter.getItemCount() - 1);
		
		// Procesar mensaje en un hilo separado
		new Thread(() -> {
			try {
				String response = "Lo siento, hubo un error al procesar tu mensaje.";
				
				if (chatbotHelper != null) {
					response = chatbotHelper.processMessage(messageText);
				} else {
					response = "El chatbot no está disponible en este momento.";
				}
				
				final String finalResponse = response;
				
				// Actualizar UI en el hilo principal
				runOnUiThread(() -> {
					try {
						// Remover mensaje "Escribiendo..." del adaptador (no está en historial)
						messageAdapter.clearMessages();
						// Reagregar historial completo (sin el mensaje "Escribiendo...")
						for (MessageAdapter.Message msg : conversationHistory) {
							messageAdapter.addMessage(msg);
						}
						
						// Agregar respuesta del bot
						MessageAdapter.Message botMessage = new MessageAdapter.Message(finalResponse, false);
						messageAdapter.addMessage(botMessage);
						conversationHistory.add(botMessage);
						
						// Scroll al final
						recyclerViewMessages.smoothScrollToPosition(messageAdapter.getItemCount() - 1);
						
						// Rehabilitar controles
						buttonSend.setEnabled(true);
						editTextMessage.setEnabled(true);
						editTextMessage.requestFocus();
					} catch (Exception e) {
						android.util.Log.e("ChatActivity", "Error al actualizar UI", e);
						buttonSend.setEnabled(true);
						editTextMessage.setEnabled(true);
					}
				});
			} catch (Exception e) {
				android.util.Log.e("ChatActivity", "Error al procesar mensaje", e);
				runOnUiThread(() -> {
					Toast.makeText(ChatActivity.this, 
						"Error: " + e.getMessage(), 
						Toast.LENGTH_SHORT).show();
					buttonSend.setEnabled(true);
					editTextMessage.setEnabled(true);
				});
			}
		}).start();
	}

	private void addBotMessage(String text) {
		MessageAdapter.Message message = new MessageAdapter.Message(text, false);
		messageAdapter.addMessage(message);
		conversationHistory.add(message);
		recyclerViewMessages.smoothScrollToPosition(messageAdapter.getItemCount() - 1);
	}

	private void showHelpDialog() {
		String mensaje =
			"Puedes preguntarme, por ejemplo:\n\n" +
			"• Cómo usar la app AppKardex\n" +
			"• Dónde ver tus calificaciones o tu kardex\n" +
			"• Pasos para registrarte como alumno o maestro\n" +
			"• Qué hacer si no puedes iniciar sesión\n" +
			"• Dudas sobre reinscripción o grupos\n\n" +
			"Escribe tu duda con tus propias palabras y te ayudo.";

		new AlertDialog.Builder(this)
			.setTitle("¿Qué puedo preguntarle al chatbot?")
			.setMessage(mensaje)
			.setPositiveButton("Entendido", null)
			.show();
	}

	@Override
	protected void onDestroy() {
		super.onDestroy();
		if (chatbotHelper != null) {
			chatbotHelper.close();
		}
	}

	@Override
	public boolean onSupportNavigateUp() {
		finish();
		return true;
	}
}

