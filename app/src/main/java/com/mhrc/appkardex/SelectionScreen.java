package com.mhrc.appkardex;

import android.content.Intent;
import android.os.Bundle;
import android.text.SpannableString;
import android.text.style.UnderlineSpan;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.TextView;
import androidx.appcompat.app.AppCompatActivity;

public class SelectionScreen extends AppCompatActivity {

	@Override
	protected void onCreate(Bundle savedInstanceState) {
		super.onCreate(savedInstanceState);
		setContentView(R.layout.activity_selection);

		Button btnRegistered = findViewById(R.id.btnRegistered);
		TextView btnRegister = findViewById(R.id.btnRegister);
		ImageView ivChatbotLogo = findViewById(R.id.ivChatbotLogo);

		// Aplicar subrayado al TextView
		String text = btnRegister.getText().toString();
		SpannableString spannableString = new SpannableString(text);
		spannableString.setSpan(new UnderlineSpan(), 0, text.length(), 0);
		btnRegister.setText(spannableString);

		// Botón "¿Ya estás inscrito?" -> Login
		btnRegistered.setOnClickListener(v -> {
			Intent intent = new Intent(SelectionScreen.this, SignInScreen.class);
			// Indicar que viene desde el menú principal para lanzar directamente el login
			intent.putExtra("fromMenu", true);
			startActivity(intent);
		});

		// Botón "Inscribirse" -> Selección de tipo de usuario
		btnRegister.setOnClickListener(v -> {
			Intent intent = new Intent(SelectionScreen.this, UserTypeSelectionActivity.class);
			startActivity(intent);
		});

		// Logo del chatbot en el menú principal -> abrir pantalla de chatbot
		if (ivChatbotLogo != null) {
			ivChatbotLogo.setOnClickListener(v -> {
				Intent chatIntent = new Intent(SelectionScreen.this, ChatActivity.class);
				startActivity(chatIntent);
			});
		}
	}
}

