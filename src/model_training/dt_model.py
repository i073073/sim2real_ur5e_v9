# src/model_training/dt_model.py
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense, Dropout, LayerNormalization
from tensorflow.keras.layers import MultiHeadAttention, Embedding
from sklearn.model_selection import train_test_split
from typing import Tuple

# --- Configuration ---
MODEL_PATH = "models/ur5e_dt_model.h5"
SEQUENCE_LENGTH = 10
NUM_FEATURES = 12 # joint_positions (6) + joint_velocities (6)
NUM_ACTIONS = 6 # joint_positions (6)

class DecisionTransformerModel:
    """Decision Transformer 모델 아키텍처."""
    def __init__(self, sequence_length: int, num_features: int, num_actions: int):
        self.sequence_length = sequence_length
        self.num_features = num_features
        self.num_actions = num_actions
        self.model = self._build_model()

    def _build_model(self) -> Model:
        """Transformer 아키텍처 정의."""
        # Input: [RTG, state, action] sequence
        # For simplicity, let's define a basic Transformer block.
        inputs = Input(shape=(self.sequence_length, self.num_features + self.num_actions + 1)) # +1 for RTG

        # Transformer Encoder Block
        attention_output = MultiHeadAttention(num_heads=4, key_dim=64)(inputs, inputs)
        attention_output = Dropout(0.1)(attention_output)
        attention_output = LayerNormalization(epsilon=1e-6)(attention_output + inputs)

        # Feed Forward Network
        ffn_output = Dense(256, activation="relu")(attention_output)
        ffn_output = Dense(self.num_features + self.num_actions + 1)(ffn_output)
        ffn_output = Dropout(0.1)(ffn_output)
        ffn_output = LayerNormalization(epsilon=1e-6)(ffn_output + attention_output)

        # Output layer (predict next action)
        # We need to extract the last action prediction from the sequence output.
        # For simplicity, let's use a dense layer on the flattened output.
        flattened_output = tf.keras.layers.Flatten()(ffn_output)
        output_layer = Dense(self.num_actions, activation="linear")(flattened_output)

        model = Model(inputs=inputs, outputs=output_layer)
        model.compile(optimizer='adam', loss='mse')
        return model

    def train(self, X_train: np.ndarray, y_train: np.ndarray, X_val: np.ndarray, y_val: np.ndarray):
        """모델 학습."""
        print("Starting DT model training...")
        self.model.fit(X_train, y_train, epochs=50, batch_size=32, validation_data=(X_val, y_val))
        print("Model training finished.")

    def save_model(self, path: str):
        """학습된 모델 저장."""
        self.model.save(path)
        print(f"Model saved to {path}")

    def load_model(self, path: str):
        """저장된 모델 로드."""
        self.model = tf.keras.models.load_model(path)
        print(f"Model loaded from {path}")

    def predict(self, input_sequence: np.ndarray) -> np.ndarray:
        """다음 상태 예측."""
        return self.model.predict(input_sequence)