#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌿 Deteksi Penyakit Daun Singkong dengan Deep Learning
Implementasi CNN dengan VGG16 untuk klasifikasi penyakit daun singkong

Author: AI Assistant
Date: 2025
"""

import tensorflow as tf
from tensorflow.keras.applications import VGG16
from tensorflow.keras.layers import Dense, Dropout, GlobalAveragePooling2D, BatchNormalization
from tensorflow.keras.models import Model, load_model
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.callbacks import ModelCheckpoint, EarlyStopping, ReduceLROnPlateau
from tensorflow.keras.optimizers import Adam
import numpy as np
import cv2
from PIL import Image
import os
import matplotlib.pyplot as plt
from datetime import datetime
import json
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Set random seeds for reproducibility
np.random.seed(42)
tf.random.set_seed(42)

class CassavaDiseaseDetector:
    """
    Complete deep learning system for cassava disease detection
    Combines CNN classification with disease recommendations
    """

    def __init__(self, model_path="models/cassava_disease_model.h5"):
        self.model_path = model_path
        self.img_size = (224, 224)
        self.num_classes = 6
        self.disease_classes = [
            'daun_sehat', 'bacterial_blight', 'brown_spot',
            'green_mite', 'mosaic', 'bukan_daun_singkong'
        ]

        # Disease information
        self.disease_info = {
            'daun_sehat': {
                'severity': 'Sehat', 'treatment': 'Tidak perlu pengobatan',
                'prevention': 'Lanjutkan perawatan rutin', 'color': '#4CAF50'
            },
            'bacterial_blight': {
                'severity': 'Tinggi', 'treatment': 'Gunakan antibiotik tembaga',
                'prevention': 'Hindari kelembaban tinggi', 'color': '#F44336'
            },
            'brown_spot': {
                'severity': 'Sedang', 'treatment': 'Fungisida berbasis tembaga',
                'prevention': 'Perbaiki drainase', 'color': '#FF9800'
            },
            'green_mite': {
                'severity': 'Sedang', 'treatment': 'Akarisida',
                'prevention': 'Monitor populasi hama', 'color': '#FF9800'
            },
            'mosaic': {
                'severity': 'Tinggi', 'treatment': 'Tidak ada obat antivirus',
                'prevention': 'Hapus tanaman terinfeksi', 'color': '#F44336'
            }
        }

        # Initialize model
        self.model = None
        self.create_model()

    def create_model(self):
        """
        Create VGG16-based CNN for disease classification
        """
        print("🏗️ Building CNN model with VGG16...")

        # Load VGG16 base
        base_model = VGG16(
            weights='imagenet',
            include_top=False,
            input_shape=(224, 224, 3)
        )

        # Fine-tune last few layers
        for layer in base_model.layers[:-4]:
            layer.trainable = False
        for layer in base_model.layers[-4:]:
            layer.trainable = True

        # Custom classification head
        x = base_model.output
        x = GlobalAveragePooling2D()(x)
        x = Dense(512, activation='relu')(x)
        x = BatchNormalization()(x)
        x = Dropout(0.5)(x)
        x = Dense(256, activation='relu')(x)
        x = BatchNormalization()(x)
        x = Dropout(0.3)(x)
        outputs = Dense(self.num_classes, activation='softmax')(x)

        self.model = Model(inputs=base_model.input, outputs=outputs, name='Cassava_Disease_CNN')

        # Compile
        self.model.compile(
            optimizer=Adam(learning_rate=0.0001),
            loss='categorical_crossentropy',
            metrics=['accuracy']
        )

        print(f"✅ Model created with {self.model.count_params()} parameters")
        return self.model

    def preprocess_image(self, image):
        """
        Preprocess image for CNN input
        """
        if isinstance(image, str):
            image = Image.open(image).convert('RGB')
        elif isinstance(image, np.ndarray):
            image = Image.fromarray(image)

        # Resize
        image = image.resize(self.img_size, Image.Resampling.LANCZOS)

        # Convert to array and VGG16 preprocessing
        img_array = np.array(image, dtype=np.float32)
        img_array = tf.keras.applications.vgg16.preprocess_input(img_array)
        img_array = np.expand_dims(img_array, axis=0)

        return img_array

    def classify_disease(self, image_path):
        """
        Complete disease classification pipeline
        """
        try:
            # Preprocessing
            processed_image = self.preprocess_image(image_path)

            # CNN Classification
            predictions = self.model.predict(processed_image, verbose=0)[0]

            # Get results
            predicted_class_idx = np.argmax(predictions)
            predicted_class = self.disease_classes[predicted_class_idx]
            confidence = float(predictions[predicted_class_idx])

            # Determine if cassava or not
            is_cassava = predicted_class != 'bukan_daun_singkong'

            return {
                'predicted_disease': predicted_class,
                'confidence': confidence,
                'is_cassava': is_cassava,
                'all_predictions': {
                    self.disease_classes[i]: float(predictions[i])
                    for i in range(len(predictions))
                }
            }

        except Exception as e:
            return {
                'error': f'Classification failed: {str(e)}',
                'predicted_disease': 'unknown',
                'confidence': 0.0,
                'is_cassava': False
            }

    def get_disease_recommendations(self, disease):
        """
        Get recommendations for detected disease
        """
        return self.disease_info.get(disease, {
            'severity': 'Unknown',
            'treatment': 'Konsultasikan dengan ahli pertanian',
            'prevention': 'Perbaiki praktik pertanian',
            'color': '#9E9E9E'
        })

    def train_model(self, data_path, epochs=50, batch_size=32):
        """
        Train the CNN model with data augmentation
        """
        print(f"🚀 Training CNN model for {epochs} epochs...")

        # Data generators with augmentation
        train_datagen = ImageDataGenerator(
            rescale=1./255,
            rotation_range=30,
            width_shift_range=0.2,
            height_shift_range=0.2,
            shear_range=0.2,
            zoom_range=0.2,
            horizontal_flip=True,
            fill_mode='nearest',
            validation_split=0.2
        )

        train_generator = train_datagen.flow_from_directory(
            data_path,
            target_size=self.img_size,
            batch_size=batch_size,
            class_mode='categorical',
            subset='training',
            shuffle=True
        )

        val_generator = train_datagen.flow_from_directory(
            data_path,
            target_size=self.img_size,
            batch_size=batch_size,
            class_mode='categorical',
            subset='validation',
            shuffle=False
        )

        # Callbacks
        callbacks = [
            ModelCheckpoint(self.model_path, save_best_only=True, monitor='val_accuracy'),
            EarlyStopping(patience=10, restore_best_weights=True),
            ReduceLROnPlateau(factor=0.5, patience=5, min_lr=1e-6)
        ]

        # Train
        history = self.model.fit(
            train_generator,
            epochs=epochs,
            validation_data=val_generator,
            callbacks=callbacks,
            verbose=1
        )

        print("✅ Training completed!")
        return history

    def evaluate_model(self, test_data_path):
        """
        Evaluate model performance
        """
        print("🔍 Evaluating model...")

        test_datagen = ImageDataGenerator(rescale=1./255)
        test_generator = test_datagen.flow_from_directory(
            test_data_path,
            target_size=self.img_size,
            batch_size=32,
            class_mode='categorical',
            shuffle=False
        )

        results = self.model.evaluate(test_generator, verbose=1)
        metrics_names = self.model.metrics_names

        evaluation = dict(zip(metrics_names, results))
        print("📊 Evaluation Results:")
        for metric, value in evaluation.items():
            print(".4f")

        return evaluation

    def visualize_prediction(self, image_path, result):
        """
        Visualize prediction results
        """
        try:
            image = Image.open(image_path)
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

            # Original image
            ax1.imshow(image)
            ax1.set_title("Gambar Input", fontsize=14, fontweight='bold')
            ax1.axis('off')

            # Prediction results
            diseases = list(result['all_predictions'].keys())
            confidences = list(result['all_predictions'].values())

            bars = ax2.barh(diseases, confidences, color='skyblue')
            ax2.set_xlabel('Confidence', fontsize=12)
            ax2.set_title(f"Hasil Prediksi\nTop: {result['predicted_disease']} ({result['confidence']:.2f})",
                         fontsize=14, fontweight='bold')

            # Highlight the predicted class
            predicted_idx = diseases.index(result['predicted_disease'])
            bars[predicted_idx].set_color('orange')

            # Add value labels
            for i, (bar, conf) in enumerate(zip(bars, confidences)):
                ax2.text(conf + 0.01, i, '.2f', va='center', fontsize=10)

            plt.tight_layout()
            return fig

        except Exception as e:
            print(f"❌ Visualization failed: {e}")
            return None

def main():
    """
    Main function to demonstrate the system
    """
    print("🌿 Deep Learning Cassava Disease Detection System")
    print("=" * 60)
    print("Implementasi CNN dengan VGG16 untuk deteksi penyakit daun singkong")
    print()

    # Initialize system
    detector = CassavaDiseaseDetector()

    # Test with sample image if exists
    test_image = "contoh daun singkong.jpg"
    if os.path.exists(test_image):
        print(f"🧪 Testing dengan gambar: {test_image}")

        # Classify disease
        result = detector.classify_disease(test_image)

        if 'error' not in result:
            print("✅ Klasifikasi berhasil!")
            print(f"🏥 Penyakit terdeteksi: {result['predicted_disease']}")
            print(f"📊 Confidence: {result['confidence']:.3f}")
            print(f"🌱 Apakah daun singkong: {result['is_cassava']}")

            # Get recommendations
            if result['is_cassava']:
                recs = detector.get_disease_recommendations(result['predicted_disease'])
                print(f"💊 Penanganan: {recs['treatment']}")
                print(f"🛡️ Pencegahan: {recs['prevention']}")

            # Visualize
            fig = detector.visualize_prediction(test_image, result)
            if fig:
                plt.show()
        else:
            print(f"❌ {result['error']}")

    else:
        print("📝 Tidak ada gambar test ditemukan.")
        print("💡 Sistem siap untuk deployment!")

    print("\n🎉 Sistem Deep Learning Cassava siap digunakan!")
    print("\n📋 Fitur yang tersedia:")
    print("- ✅ Klasifikasi penyakit daun singkong")
    print("- ✅ Deteksi daun singkong vs bukan singkong")
    print("- ✅ Rekomendasi penanganan penyakit")
    print("- ✅ Visualisasi hasil prediksi")
    print("- ✅ Training dengan data augmentation")
    print("- ✅ Evaluasi performa model")

if __name__ == "__main__":
    main()