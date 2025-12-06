package com.mhrc.appkardex;

import android.view.LayoutInflater;
import android.view.View;
import android.view.ViewGroup;
import android.widget.LinearLayout;
import android.widget.TextView;
import androidx.annotation.NonNull;
import androidx.core.content.ContextCompat;
import androidx.recyclerview.widget.RecyclerView;
import com.google.android.material.card.MaterialCardView;
import java.util.ArrayList;
import java.util.List;

public class MessageAdapter extends RecyclerView.Adapter<MessageAdapter.MessageViewHolder> {

	private List<Message> messages;

	public MessageAdapter() {
		this.messages = new ArrayList<>();
	}

	public void addMessage(Message message) {
		messages.add(message);
		notifyItemInserted(messages.size() - 1);
	}

	public void clearMessages() {
		messages.clear();
		notifyDataSetChanged();
	}

	@NonNull
	@Override
	public MessageViewHolder onCreateViewHolder(@NonNull ViewGroup parent, int viewType) {
		View view = LayoutInflater.from(parent.getContext())
			.inflate(R.layout.item_message, parent, false);
		return new MessageViewHolder(view);
	}

	@Override
	public void onBindViewHolder(@NonNull MessageViewHolder holder, int position) {
		Message message = messages.get(position);
		holder.bind(message);
	}

	@Override
	public int getItemCount() {
		return messages.size();
	}

	static class MessageViewHolder extends RecyclerView.ViewHolder {
		private TextView textViewMessage;
		private MaterialCardView cardMessage;
		private LinearLayout rootLayout;

		MessageViewHolder(@NonNull View itemView) {
			super(itemView);
			textViewMessage = itemView.findViewById(R.id.textViewMessage);
			cardMessage = itemView.findViewById(R.id.cardMessage);
			rootLayout = (LinearLayout) itemView;
		}

		void bind(Message message) {
			textViewMessage.setText(message.getText());
			
			if (message.isUser()) {
				cardMessage.setCardBackgroundColor(
					ContextCompat.getColor(itemView.getContext(), R.color.primary));
				textViewMessage.setTextColor(
					ContextCompat.getColor(itemView.getContext(), R.color.white));
				rootLayout.setGravity(android.view.Gravity.END);
			} else {
				cardMessage.setCardBackgroundColor(
					ContextCompat.getColor(itemView.getContext(), R.color.label_background));
				textViewMessage.setTextColor(
					ContextCompat.getColor(itemView.getContext(), R.color.black));
				rootLayout.setGravity(android.view.Gravity.START);
			}
		}
	}

	public static class Message {
		private String text;
		private boolean isUser;

		public Message(String text, boolean isUser) {
			this.text = text;
			this.isUser = isUser;
		}

		public String getText() {
			return text;
		}

		public boolean isUser() {
			return isUser;
		}
	}
}

