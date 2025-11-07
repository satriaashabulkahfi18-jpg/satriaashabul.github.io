#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌿 Deteksi Penyakit Daun Singkong dengan Deep Learning - Step by Step
Implementasi CNN dengan VGG16 untuk klasifikasi penyakit daun singkong

Author: AI Assistant
Date: 2025
"""

# ================================
# STEP 1: IMPORT LIBRARIES
# ================================
print("STEP 1: Importing libraries...")

import tensorflow as tf
from tensorflow.keras.applications import VGG16
from tensorflow.keras.layers import Dense, Dropout, GlobalAveragePooling2D, BatchNormalization
from tensorflow.keras.models import Model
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

print("✅ Libraries imported successfully!")
print(f"TensorFlow version: {tf.__version__}")
print()

# ================================
# STEP 2: CONFIGURATION
# ================================
print("STEP 2: Setting up configuration...")

class Config:
    IMG_SIZE = (224, 224)
    BATCH_SIZE = 32
    EPOCHS = 50
    LEARNING_RATE = 0.0001
    NUM_CLASSES = 6

    # Categories
    DISEASE_CLASSES = [
        'daun_sehat', 'bacterial_blight', 'brown_spot',
        'green_mite', 'mosaic', 'bukan_daun_singkong'
    ]

    # Model paths
    MODEL_PATH = 'models/cassava_disease_model.h5'

config = Config()
print("✅ Configuration loaded!")
print(f"Image size: {config.IMG_SIZE}")
print(f"Number of classes: {config.NUM_CLASSES}")
print(f"Classes: {config.DISEASE_CLASSES}")
print()

# ================================
# STEP 3: CREATE CNN MODEL WITH VGG16
# ================================
print("STEP 3: Creating CNN model with VGG16...")

def create_cnn_model():
    """
    Create VGG16-based CNN for disease classification
    """
    print("🏗️ Building CNN model...")

    # Load VGG16 base model
    base_model = VGG16(
        weights='imagenet',      # Use pretrained weights from ImageNet
        include_top=False,       # Remove the classification head
        input_shape=(224, 224, 3)  # Input shape for our images
    )

    # Freeze most layers, fine-tune only last few
    for layer in base_model.layers[:-4]:
        layer.trainable = False
    for layer in base_model.layers[-4:]:
        layer.trainable = True

    print("📋 VGG16 base model loaded and configured")
    print(f"Total base model layers: {len(base_model.layers)}")
    print(f"Trainable layers: {sum([1 for layer in base_model.layers if layer.trainable])}")

    # Add custom classification head
    x = base_model.output
    x = GlobalAveragePooling2D()(x)  # Convert feature maps to 1D
    x = Dense(512, activation='relu')(x)
    x = BatchNormalization()(x)
    x = Dropout(0.5)(x)  # Prevent overfitting
    x = Dense(256, activation='relu')(x)
    x = BatchNormalization()(x)
    x = Dropout(0.3)(x)
    outputs = Dense(config.NUM_CLASSES, activation='softmax')(x)

    # Create final model
    model = Model(inputs=base_model.input, outputs=outputs, name='Cassava_Disease_CNN')

    # Compile model
    model.compile(
        optimizer=Adam(learning_rate=config.LEARNING_RATE),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    print(f"✅ Model created with {model.count_params()} parameters")
    return model

# Create the model
model = create_cnn_model()
print("Model summary:")
model.summary()
print()

# ================================
# STEP 4: DISEASE RECOMMENDATIONS
# ================================
print("STEP 4: Setting up disease recommendations...")

def get_disease_recommendations(disease):
    """
    Get recommendations for detected disease
    """
    recommendations = {
        'daun_sehat': {
            'severity': 'Sehat',
            'treatment': 'Tidak perlu pengobatan',
            'prevention': 'Lanjutkan perawatan rutin',
            'color': '#4CAF50'
        },
        'bacterial_blight': {
            'severity': 'Tinggi',
            'treatment': 'Gunakan antibiotik tembaga atau fungisida berbasis tembaga',
            'prevention': 'Hindari kelembaban tinggi, perbaiki drainase',
            'color': '#F44336'
        },
        'brown_spot': {
            'severity': 'Sedang',
            'treatment': 'Fungisida berbasis tembaga atau mankozeb',
            'prevention': 'Perbaiki drainase, hindari irigasi berlebih',
            'color': '#FF9800'
        },
        'green_mite': {
            'severity': 'Sedang',
            'treatment': 'Akarisida seperti abamektin atau dimetoat',
            'prevention': 'Monitor populasi hama secara rutin',
            'color': '#FF9800'
        },
        'mosaic': {
            'severity': 'Tinggi',
            'treatment': 'Tidak ada obat antivirus efektif',
            'prevention': 'Hapus tanaman terinfeksi, gunakan varietas tahan',
            'color': '#F44336'
        }
    }

    return recommendations.get(disease, {
        'severity': 'Unknown',
        'treatment': 'Konsultasikan dengan ahli pertanian',
        'prevention': 'Perbaiki praktik pertanian',
        'color': '#9E9E9E'
    })

print("✅ Disease recommendations loaded!")
print()

# ================================
# STEP 5: IMAGE PREPROCESSING FUNCTION
# ================================
print("STEP 5: Creating image preprocessing function...")

def preprocess_image(image):
    """
    Preprocess image for CNN input
    """
    if isinstance(image, str):
        # Load image from file path
        image = Image.open(image).convert('RGB')
        print(f"📷 Loaded image from: {image}")
    elif isinstance(image, np.ndarray):
        # Convert numpy array to PIL Image
        image = Image.fromarray(image)

    # Resize image to match model input
    image = image.resize(config.IMG_SIZE, Image.Resampling.LANCZOS)
    print(f"🔄 Resized to: {config.IMG_SIZE}")

    # Convert to numpy array
    img_array = np.array(image, dtype=np.float32)
    print(f"🔢 Converted to array with shape: {img_array.shape}")

    # Apply VGG16 preprocessing (mean subtraction, scaling)
    img_array = tf.keras.applications.vgg16.preprocess_input(img_array)
    print("🧠 Applied VGG16 preprocessing")

    # Add batch dimension
    img_array = np.expand_dims(img_array, axis=0)
    print(f"📦 Added batch dimension, final shape: {img_array.shape}")

    return img_array

print("✅ Image preprocessing function ready!")
print()

# ================================
# STEP 6: DISEASE CLASSIFICATION FUNCTION
# ================================
print("STEP 6: Creating disease classification function...")

def classify_disease(image_path, model):
    """
    Complete disease classification pipeline
    """
    try:
        print(f"🔍 Starting classification for: {image_path}")

        # Step 1: Preprocess the image
        print("1️⃣ Preprocessing image...")
        processed_image = preprocess_image(image_path)

        # Step 2: Make prediction
        print("2️⃣ Running CNN prediction...")
        predictions = model.predict(processed_image, verbose=0)[0]
        print(f"📊 Raw predictions: {predictions}")

        # Step 3: Get results
        predicted_class_idx = np.argmax(predictions)
        predicted_class = config.DISEASE_CLASSES[predicted_class_idx]
        confidence = float(predictions[predicted_class_idx])

        print(f"🏆 Predicted class index: {predicted_class_idx}")
        print(f"🏥 Predicted disease: {predicted_class}")
        print(f"📊 Confidence: {confidence:.4f}")

        # Step 4: Determine if cassava leaf
        is_cassava = predicted_class != 'bukan_daun_singkong'
        print(f"🌱 Is cassava leaf: {is_cassava}")

        # Step 5: Prepare results
        result = {
            'predicted_disease': predicted_class,
            'confidence': confidence,
            'is_cassava': is_cassava,
            'all_predictions': {
                config.DISEASE_CLASSES[i]: float(predictions[i])
                for i in range(len(predictions))
            }
        }

        print("✅ Classification completed successfully!")
        return result

    except Exception as e:
        print(f"❌ Classification failed: {str(e)}")
        return {
            'error': f'Classification failed: {str(e)}',
            'predicted_disease': 'unknown',
            'confidence': 0.0,
            'is_cassava': False
        }

print("✅ Disease classification function ready!")
print()

# ================================
# STEP 7: VISUALIZATION FUNCTION
# ================================
print("STEP 7: Creating visualization function...")

def visualize_prediction(image_path, result):
    """
    Visualize prediction results
    """
    try:
        print("📊 Creating visualization...")

        # Load and display original image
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

        # Add value labels on bars
        for i, (bar, conf) in enumerate(zip(bars, confidences)):
            ax2.text(conf + 0.01, i, '.2f', va='center', fontsize=10)

        plt.tight_layout()
        print("✅ Visualization created!")
        return fig

    except Exception as e:
        print(f"❌ Visualization failed: {e}")
        return None

print("✅ Visualization function ready!")
print()

# ================================
# STEP 8: TRAINING FUNCTION
# ================================
print("STEP 8: Creating training function...")

def train_model(model, data_path, epochs=10):  # Reduced epochs for demo
    """
    Train the CNN model with data augmentation
    """
    print(f"🚀 Training CNN model for {epochs} epochs...")
    print(f"📁 Data path: {data_path}")

    # Data augmentation for training
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=30,      # Random rotation
        width_shift_range=0.2,  # Horizontal shift
        height_shift_range=0.2, # Vertical shift
        shear_range=0.2,        # Shearing
        zoom_range=0.2,         # Zoom
        horizontal_flip=True,   # Horizontal flip
        fill_mode='nearest',
        validation_split=0.2    # 20% for validation
    )

    print("🔄 Creating data generators...")

    # Training generator
    train_generator = train_datagen.flow_from_directory(
        data_path,
        target_size=config.IMG_SIZE,
        batch_size=config.BATCH_SIZE,
        class_mode='categorical',
        subset='training',
        shuffle=True
    )

    # Validation generator
    val_generator = train_datagen.flow_from_directory(
        data_path,
        target_size=config.IMG_SIZE,
        batch_size=config.BATCH_SIZE,
        class_mode='categorical',
        subset='validation',
        shuffle=False
    )

    print(f"📊 Training samples: {train_generator.samples}")
    print(f"📊 Validation samples: {val_generator.samples}")
    print(f"📊 Class names: {list(train_generator.class_indices.keys())}")

    # Callbacks for better training
    callbacks = [
        ModelCheckpoint(config.MODEL_PATH, save_best_only=True, monitor='val_accuracy'),
        EarlyStopping(patience=5, restore_best_weights=True),  # Stop if no improvement
        ReduceLROnPlateau(factor=0.5, patience=3, min_lr=1e-6)  # Reduce LR if plateau
    ]

    print("🏃 Starting training...")
    print("This may take several minutes depending on your dataset size...")

    # Train the model
    history = model.fit(
        train_generator,
        epochs=epochs,
        validation_data=val_generator,
        callbacks=callbacks,
        verbose=1
    )

    print("✅ Training completed!")
    return history

print("✅ Training function ready!")
print()

# ================================
# STEP 9: DEMO SYSTEM
# ================================
print("STEP 9: Running system demo...")

def demo_system():
    """
    Demonstrate the complete cassava disease detection system
    """
    print("🌿 Deep Learning Cassava Disease Detection System Demo")
    print("=" * 70)

    # Show system capabilities
    print("🎯 System Capabilities:")
    print("✅ CNN with VGG16 architecture")
    print("✅ 6-class classification (5 diseases + non-cassava)")
    print("✅ Transfer learning from ImageNet")
    print("✅ Data augmentation for robust training")
    print("✅ Disease treatment recommendations")
    print("✅ Real-time prediction and visualization")
    print()

    # Show disease categories
    print("🏥 Disease Categories:")
    for i, disease in enumerate(config.DISEASE_CLASSES, 1):
        print(f"{i}. {disease}")
    print()

    # Test with sample image
    test_image = "contoh daun singkong.jpg"
    if os.path.exists(test_image):
        print(f"🧪 Testing with sample image: {test_image}")
        print("-" * 50)

        # Classify disease
        result = classify_disease(test_image, model)

        if 'error' not in result:
            print("✅ Classification successful!")
            print(f"🏥 Disease detected: {result['predicted_disease']}")
            print(f"📊 Confidence: {result['confidence']:.3f}")
            print(f"🌱 Is cassava leaf: {result['is_cassava']}")
            print()

            # Show all predictions
            print("📈 All predictions:")
            for disease, conf in result['all_predictions'].items():
                marker = "👉" if disease == result['predicted_disease'] else "  "
                print(".3f")
            print()

            # Get recommendations
            if result['is_cassava']:
                recs = get_disease_recommendations(result['predicted_disease'])
                print("💊 Treatment Recommendations:")
                print(f"Severity: {recs['severity']}")
                print(f"Treatment: {recs['treatment']}")
                print(f"Prevention: {recs['prevention']}")
                print()

            # Visualize results
            print("📊 Creating visualization...")
            fig = visualize_prediction(test_image, result)
            if fig:
                plt.show()
                print("✅ Visualization displayed!")
            else:
                print("❌ Could not create visualization")

        else:
            print(f"❌ Classification failed: {result['error']}")

    else:
        print("📝 No test image found.")
        print("💡 To test the system:")
        print("   1. Add a cassava leaf image named 'contoh daun singkong.jpg'")
        print("   2. Or modify the test_image variable to point to your image")
        print("   3. Run this script again")

    print()
    print("🎉 Demo completed!")
    print("=" * 70)

# ================================
# STEP 10: MAIN EXECUTION
# ================================
if __name__ == "__main__":
    print("🚀 Starting Cassava Disease Detection System...")
    print()

    # Run the demo
    demo_system()

    print()
    print("💡 Next Steps:")
    print("1. Prepare dataset with cassava leaf images")
    print("2. Run training: train_model(model, 'path/to/dataset')")
    print("3. Test with new images: classify_disease('image.jpg', model)")
    print("4. Deploy to production environment")
    print()
    print("🎯 Happy coding!")