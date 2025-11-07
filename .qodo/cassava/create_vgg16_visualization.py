#!/usr/bin/env python3
"""
VGG16 Model Architecture and Workflow Visualization Generator
Creates comprehensive visualizations for the cassava disease classification system
"""

import tensorflow as tf
from tensorflow.keras.applications.vgg16 import VGG16
from tensorflow.keras.models import Model
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import os
import json
from datetime import datetime

def create_vgg16_architecture_diagram(save_path='vgg16_architecture.png'):
    """Create VGG16 architecture diagram"""
    print("Creating VGG16 architecture diagram...")

    # Load VGG16 model to get architecture details
    base_model = VGG16(weights=None, include_top=False, input_shape=(224, 224, 3))

    # Create figure
    fig, ax = plt.subplots(figsize=(15, 10))
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Define layer positions and information
    layers_info = [
        ("Input\n224×224×3", 1, 8.5, "lightblue"),
        ("Conv2D\n64 filters\n3×3", 3, 8.5, "lightgreen"),
        ("Conv2D\n64 filters\n3×3", 3, 7.5, "lightgreen"),
        ("MaxPool\n2×2", 3, 6.5, "orange"),
        ("Conv2D\n128 filters\n3×3", 5, 8.5, "lightgreen"),
        ("Conv2D\n128 filters\n3×3", 5, 7.5, "lightgreen"),
        ("MaxPool\n2×2", 5, 6.5, "orange"),
        ("Conv2D\n256 filters\n3×3", 7, 8.5, "lightgreen"),
        ("Conv2D\n256 filters\n3×3", 7, 7.5, "lightgreen"),
        ("Conv2D\n256 filters\n3×3", 7, 6.5, "lightgreen"),
        ("MaxPool\n2×2", 7, 5.5, "orange"),
        ("Conv2D\n512 filters\n3×3", 9, 8.5, "lightgreen"),
        ("Conv2D\n512 filters\n3×3", 9, 7.5, "lightgreen"),
        ("Conv2D\n512 filters\n3×3", 9, 6.5, "lightgreen"),
        ("MaxPool\n2×2", 9, 5.5, "orange"),
        ("Conv2D\n512 filters\n3×3", 11, 8.5, "lightgreen"),
        ("Conv2D\n512 filters\n3×3", 11, 7.5, "lightgreen"),
        ("Conv2D\n512 filters\n3×3", 11, 6.5, "lightgreen"),
        ("MaxPool\n2×2", 11, 5.5, "orange"),
        ("Flatten", 13, 7.5, "yellow"),
        ("Dense\n4096", 13, 6.5, "lightcoral"),
        ("Dense\n4096", 13, 5.5, "lightcoral"),
        ("Dense\n5\n(Classes)", 13, 4.5, "red")
    ]

    # Draw layers
    for layer_name, x, y, color in layers_info:
        ax.add_patch(plt.Rectangle((x-0.4, y-0.2), 0.8, 0.4, fill=True, color=color, alpha=0.7))
        ax.text(x, y, layer_name, ha='center', va='center', fontsize=8, fontweight='bold')

    # Draw connections
    for i in range(len(layers_info)-1):
        x1, y1 = layers_info[i][1], layers_info[i][2]
        x2, y2 = layers_info[i+1][1], layers_info[i+1][2]
        ax.arrow(x1+0.4, y1, x2-x1-0.8, y2-y1, head_width=0.05, head_length=0.1,
                fc='gray', ec='gray', alpha=0.6)

    # Title
    ax.text(7.5, 9.5, 'VGG16 Architecture for Cassava Disease Classification',
            ha='center', fontsize=16, fontweight='bold')

    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"VGG16 architecture diagram saved to {save_path}")

def create_workflow_diagram(save_path='workflow_diagram.png'):
    """Create complete workflow diagram from user input to result"""
    print("Creating workflow diagram...")

    fig, ax = plt.subplots(figsize=(16, 12))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 12)
    ax.axis('off')

    # Define workflow steps
    steps = [
        ("User Upload\nImage", 2, 10, "lightblue", "👤"),
        ("Image Validation", 4, 10, "lightgreen", "✅"),
        ("Preprocessing\n(Resize 224×224)", 6, 10, "lightyellow", "🔄"),
        ("VGG16 Model\nPrediction", 8, 10, "orange", "🧠"),
        ("Disease\nClassification", 10, 10, "red", "🏥"),
        ("Confidence\nScoring", 12, 10, "purple", "📊"),
        ("Result Display\n& Recommendations", 14, 10, "lightcoral", "💊"),
        ("Database\nStorage", 14, 8, "gray", "💾"),
        ("History\nUpdate", 14, 6, "gray", "📈")
    ]

    # Draw main workflow steps
    for step_name, x, y, color, icon in steps:
        ax.add_patch(plt.Rectangle((x-1, y-0.5), 2, 1, fill=True, color=color, alpha=0.7))
        ax.text(x, y+0.2, icon, ha='center', fontsize=20)
        ax.text(x, y-0.2, step_name, ha='center', va='center', fontsize=9, fontweight='bold')

    # Draw connections
    for i in range(len(steps)-1):
        x1, y1 = steps[i][1], steps[i][2]
        x2, y2 = steps[i+1][1], steps[i+1][2]
        ax.arrow(x1+1, y1, x2-x1-2, y2-y1, head_width=0.1, head_length=0.2,
                fc='blue', ec='blue', alpha=0.8, linewidth=2)

    # Add data flow annotations
    annotations = [
        ("Raw Image\n(.jpg/.png)", 2, 8.5),
        ("Validated Image", 4, 8.5),
        ("Preprocessed Array\n(224×224×3)", 6, 8.5),
        ("Feature Maps", 8, 8.5),
        ("Predicted Class\n+ Confidence", 10, 8.5),
        ("Disease Info\n+ Treatment", 12, 8.5),
        ("User Display", 14, 8.5)
    ]

    for text, x, y in annotations:
        ax.text(x, y, text, ha='center', va='center', fontsize=8,
               bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.8))

    # Add technical details box
    ax.add_patch(plt.Rectangle((0.5, 0.5), 15, 2, fill=True, color='lightgray', alpha=0.3))
    ax.text(8, 1.5, 'Technical Details: TensorFlow/Keras Backend • VGG16 Architecture • 5-Class Classification\nInput: RGB Images • Output: Disease Prediction + Confidence Scores + Treatment Recommendations',
            ha='center', va='center', fontsize=10, fontweight='bold')

    # Title
    ax.text(8, 11.5, 'Cassava Disease Classification System - Complete Workflow',
            ha='center', fontsize=18, fontweight='bold')

    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Workflow diagram saved to {save_path}")

def create_model_summary_visualization(save_path='model_summary_visualization.png'):
    """Create model summary visualization"""
    print("Creating model summary visualization...")

    # Load the actual model to get summary
    try:
        model = tf.keras.models.load_model('model/vggnew_model.h5')
        print("Model loaded successfully for summary")
    except:
        # Fallback to base VGG16 if custom model not available
        base_model = VGG16(weights=None, include_top=False, input_shape=(224, 224, 3))
        x = tf.keras.layers.Flatten()(base_model.output)
        x = tf.keras.layers.Dense(4096, activation='relu')(x)
        x = tf.keras.layers.Dense(4096, activation='relu')(x)
        x = tf.keras.layers.Dense(5, activation='softmax')(x)
        model = Model(inputs=base_model.input, outputs=x)
        print("Using base VGG16 architecture for summary")

    # Get model summary as text
    summary_lines = []
    model.summary(print_fn=lambda x: summary_lines.append(x))

    # Create visualization
    fig, ax = plt.subplots(figsize=(14, 10))

    # Title
    ax.text(0.5, 0.95, 'VGG16 Model Summary - Cassava Disease Classification',
            ha='center', fontsize=16, fontweight='bold', transform=ax.transAxes)

    # Model architecture text
    summary_text = '\n'.join(summary_lines[-20:])  # Last 20 lines contain the summary
    ax.text(0.05, 0.8, f'Model Architecture:\n{summary_text}',
            fontsize=10, fontfamily='monospace', transform=ax.transAxes,
            bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.3))

    # Key metrics
    total_params = sum([layer.count_params() for layer in model.layers])
    trainable_params = sum([layer.count_params() for layer in model.layers if layer.trainable])

    metrics_text = f"""
Total Parameters: {total_params:,}
Trainable Parameters: {trainable_params:,}
Non-trainable Parameters: {total_params - trainable_params:,}

Input Shape: (224, 224, 3)
Output Shape: (5,) - 5 Disease Classes
Activation: Softmax (Multi-class)

Classes:
• Bacterial Blight
• Brown Spot
• Green Mite
• Healthy Leaf
• Mosaic Disease
"""

    ax.text(0.6, 0.7, metrics_text, fontsize=11, transform=ax.transAxes,
            bbox=dict(boxstyle="round,pad=0.5", facecolor="lightgreen", alpha=0.3))

    # Layer information
    layer_info = """
Layer Types Used:
• Convolutional Layers (Conv2D): Feature extraction
• Max Pooling Layers: Dimensionality reduction
• Dense Layers: Classification
• Flatten Layer: Tensor reshaping

Key Features:
• 13 Convolutional layers
• 5 Max Pooling layers
• 3 Fully connected layers
• ReLU activation functions
"""

    ax.text(0.05, 0.3, layer_info, fontsize=11, transform=ax.transAxes,
            bbox=dict(boxstyle="round,pad=0.5", facecolor="lightyellow", alpha=0.3))

    ax.axis('off')
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Model summary visualization saved to {save_path}")

def create_data_flow_diagram(save_path='data_flow_diagram.png'):
    """Create data flow diagram showing tensor transformations"""
    print("Creating data flow diagram...")

    fig, ax = plt.subplots(figsize=(16, 10))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Data transformations
    transformations = [
        ("Input Image\n224×224×3\n(RGB)", 2, 8, "lightblue"),
        ("Conv Block 1\n112×112×64", 4, 8, "lightgreen"),
        ("Pool 1\n56×56×64", 6, 8, "orange"),
        ("Conv Block 2\n56×56×128", 8, 8, "lightgreen"),
        ("Pool 2\n28×28×128", 10, 8, "orange"),
        ("Conv Block 3\n28×28×256", 12, 8, "lightgreen"),
        ("Pool 3\n14×14×256", 14, 8, "orange"),
        ("Conv Block 4\n14×14×512", 6, 6, "lightgreen"),
        ("Pool 4\n7×7×512", 8, 6, "orange"),
        ("Conv Block 5\n7×7×512", 10, 6, "lightgreen"),
        ("Pool 5\n3×3×512", 12, 6, "orange"),
        ("Flatten\n4608", 14, 6, "yellow"),
        ("Dense 4096", 6, 4, "lightcoral"),
        ("Dense 4096", 8, 4, "lightcoral"),
        ("Output\n5 Classes\n(Softmax)", 10, 4, "red")
    ]

    # Draw transformation boxes
    for desc, x, y, color in transformations:
        ax.add_patch(plt.Rectangle((x-1, y-0.4), 2, 0.8, fill=True, color=color, alpha=0.7))
        ax.text(x, y, desc, ha='center', va='center', fontsize=9, fontweight='bold')

    # Draw flow arrows
    flow_connections = [
        (2, 8, 4, 8), (4, 8, 6, 8), (6, 8, 8, 8), (8, 8, 10, 8),
        (10, 8, 12, 8), (12, 8, 14, 8), (14, 8, 6, 6), (6, 6, 8, 6),
        (8, 6, 10, 6), (10, 6, 12, 6), (12, 6, 14, 6), (14, 6, 6, 4),
        (6, 4, 8, 4), (8, 4, 10, 4)
    ]

    for x1, y1, x2, y2 in flow_connections:
        ax.arrow(x1+1, y1, x2-x1-2, y2-y1, head_width=0.08, head_length=0.15,
                fc='blue', ec='blue', alpha=0.8, linewidth=2)

    # Add annotations
    annotations = [
        ("Feature\nExtraction", 8, 9.2),
        ("Spatial\nReduction", 8, 7.2),
        ("Classification", 8, 5.2),
        ("Final\nPrediction", 10, 3.2)
    ]

    for text, x, y in annotations:
        ax.add_patch(plt.Rectangle((x-1, y-0.3), 2, 0.6, fill=True, color='white', alpha=0.9,
                                  edgecolor='gray', linewidth=1))
        ax.text(x, y, text, ha='center', va='center', fontsize=10, fontweight='bold')

    # Title
    ax.text(8, 9.7, 'Data Flow Through VGG16 Network - Tensor Transformations',
            ha='center', fontsize=16, fontweight='bold')

    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Data flow diagram saved to {save_path}")

def create_complete_visualization_report():
    """Create all visualizations and generate HTML report"""
    print("Creating complete visualization suite...")

    # Generate all visualizations
    create_vgg16_architecture_diagram()
    create_workflow_diagram()
    create_model_summary_visualization()
    create_data_flow_diagram()

    # Create HTML report
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>VGG16 Model Visualization - Cassava Disease Classification</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1400px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f8f9fa;
        }}
        .header {{
            background: linear-gradient(135deg, #1B5E20, #4CAF50);
            color: white;
            padding: 40px;
            border-radius: 15px;
            text-align: center;
            margin-bottom: 30px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.2);
        }}
        .header h1 {{
            margin: 0;
            font-size: 3em;
            font-weight: 300;
        }}
        .header p {{
            margin: 15px 0 0 0;
            opacity: 0.9;
            font-size: 1.2em;
        }}
        .section {{
            background: white;
            padding: 30px;
            margin-bottom: 25px;
            border-radius: 12px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .section h2 {{
            color: #1B5E20;
            border-bottom: 4px solid #4CAF50;
            padding-bottom: 15px;
            margin-top: 0;
            font-size: 2em;
        }}
        .visualization-container {{
            text-align: center;
            margin: 30px 0;
        }}
        .visualization-container img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }}
        .caption {{
            margin-top: 15px;
            font-style: italic;
            color: #666;
            font-size: 1.1em;
        }}
        .info-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin: 25px 0;
        }}
        .info-card {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            border-left: 4px solid #4CAF50;
        }}
        .info-card h3 {{
            margin-top: 0;
            color: #1B5E20;
        }}
        .tech-specs {{
            background: #e8f5e8;
            border: 1px solid #4CAF50;
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
        }}
        .tech-specs h3 {{
            color: #1B5E20;
            margin-top: 0;
        }}
        .tech-specs ul {{
            margin: 0;
            padding-left: 20px;
        }}
        .tech-specs li {{
            margin: 8px 0;
        }}
        .workflow-steps {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin: 25px 0;
        }}
        .step {{
            background: linear-gradient(135deg, #e3f2fd, #bbdefb);
            padding: 20px;
            border-radius: 10px;
            text-align: center;
            border: 2px solid #2196F3;
        }}
        .step-number {{
            font-size: 2em;
            font-weight: bold;
            color: #1976D2;
        }}
        .step-title {{
            font-weight: bold;
            margin: 10px 0;
            color: #0D47A1;
        }}
        .footer {{
            text-align: center;
            color: #666;
            margin-top: 50px;
            padding: 30px;
            border-top: 2px solid #4CAF50;
            background: white;
            border-radius: 10px;
        }}
        @media (max-width: 768px) {{
            .header h1 {{
                font-size: 2em;
            }}
            .workflow-steps {{
                grid-template-columns: 1fr;
            }}
            .info-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🧠 VGG16 Model Visualization</h1>
        <p>Cassava Disease Classification System - Complete Architecture & Workflow</p>
        <p>Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    </div>

    <div class="section">
        <h2>📋 System Overview</h2>
        <div class="info-grid">
            <div class="info-card">
                <h3>🎯 Purpose</h3>
                <p>Automated classification of cassava leaf diseases using deep learning to help farmers identify and treat plant diseases early.</p>
            </div>
            <div class="info-card">
                <h3>🧠 Model</h3>
                <p>VGG16 Convolutional Neural Network fine-tuned for 5-class classification of cassava diseases.</p>
            </div>
            <div class="info-card">
                <h3>📊 Classes</h3>
                <p>Bacterial Blight, Brown Spot, Green Mite, Healthy Leaf, Mosaic Disease</p>
            </div>
            <div class="info-card">
                <h3>🔧 Technology</h3>
                <p>TensorFlow/Keras backend with transfer learning approach using ImageNet pre-trained weights.</p>
            </div>
        </div>
    </div>

    <div class="section">
        <h2>🔄 Complete Workflow</h2>
        <div class="workflow-steps">
            <div class="step">
                <div class="step-number">1</div>
                <div class="step-title">User Input</div>
                <p>Upload cassava leaf image</p>
            </div>
            <div class="step">
                <div class="step-number">2</div>
                <div class="step-title">Preprocessing</div>
                <p>Resize to 224×224, normalize</p>
            </div>
            <div class="step">
                <div class="step-number">3</div>
                <div class="step-title">Feature Extraction</div>
                <p>VGG16 convolutional layers</p>
            </div>
            <div class="step">
                <div class="step-number">4</div>
                <div class="step-title">Classification</div>
                <p>Dense layers predict disease</p>
            </div>
            <div class="step">
                <div class="step-number">5</div>
                <div class="step-title">Results</div>
                <p>Disease diagnosis & treatment</p>
            </div>
        </div>
    </div>

    <div class="section">
        <h2>🏗️ VGG16 Architecture</h2>
        <div class="visualization-container">
            <img src="vgg16_architecture.png" alt="VGG16 Architecture Diagram">
            <p class="caption">Complete VGG16 network architecture showing all convolutional blocks, pooling layers, and dense classification layers</p>
        </div>
    </div>

    <div class="section">
        <h2>📊 Data Flow & Transformations</h2>
        <div class="visualization-container">
            <img src="data_flow_diagram.png" alt="Data Flow Diagram">
            <p class="caption">Tensor transformations through the network showing how input image dimensions change at each layer</p>
        </div>
    </div>

    <div class="section">
        <h2>🔄 System Workflow</h2>
        <div class="visualization-container">
            <img src="workflow_diagram.png" alt="System Workflow">
            <p class="caption">End-to-end workflow from user image upload to final disease diagnosis and treatment recommendations</p>
        </div>
    </div>

    <div class="section">
        <h2>📈 Model Summary</h2>
        <div class="visualization-container">
            <img src="model_summary_visualization.png" alt="Model Summary">
            <p class="caption">Detailed model architecture summary with parameter counts and layer information</p>
        </div>
    </div>

    <div class="section">
        <h2>⚙️ Technical Specifications</h2>
        <div class="tech-specs">
            <h3>Model Configuration</h3>
            <ul>
                <li><strong>Base Architecture:</strong> VGG16 (Visual Geometry Group 16)</li>
                <li><strong>Input Shape:</strong> 224 × 224 × 3 (RGB images)</li>
                <li><strong>Output Classes:</strong> 5 (Bacterial Blight, Brown Spot, Green Mite, Healthy, Mosaic)</li>
                <li><strong>Pre-trained Weights:</strong> ImageNet</li>
                <li><strong>Fine-tuning:</strong> Last 3 convolutional blocks + fully connected layers</li>
            </ul>

            <h3>Layer Details</h3>
            <ul>
                <li><strong>Convolutional Layers:</strong> 13 Conv2D layers with 3×3 kernels</li>
                <li><strong>Pooling Layers:</strong> 5 MaxPooling2D layers with 2×2 pool size</li>
                <li><strong>Dense Layers:</strong> 3 fully connected layers (4096 → 4096 → 5)</li>
                <li><strong>Activation:</strong> ReLU for hidden layers, Softmax for output</li>
                <li><strong>Regularization:</strong> Dropout layers for overfitting prevention</li>
            </ul>

            <h3>Training Configuration</h3>
            <ul>
                <li><strong>Optimizer:</strong> Adam or SGD with momentum</li>
                <li><strong>Loss Function:</strong> Categorical Cross-Entropy</li>
                <li><strong>Batch Size:</strong> 32 images</li>
                <li><strong>Learning Rate:</strong> 0.001 (with decay)</li>
                <li><strong>Data Augmentation:</strong> Rotation, flip, zoom, brightness adjustment</li>
            </ul>
        </div>
    </div>

    <div class="footer">
        <h3>🚀 Ready for Deployment</h3>
        <p>This VGG16-based cassava disease classification system is optimized for agricultural applications,<br>
        providing accurate and fast disease diagnosis to support farmers in disease management.</p>
        <p><strong>Generated Files:</strong> vgg16_architecture.png, workflow_diagram.png, data_flow_diagram.png, model_summary_visualization.png</p>
    </div>
</body>
</html>
"""

    with open('VGG16_Model_Visualization.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

    print("Complete visualization report generated!")

def main():
    """Main function"""
    try:
        create_complete_visualization_report()
        print("\n" + "="*60)
        print("VGG16 MODEL VISUALIZATION COMPLETED SUCCESSFULLY!")
        print("="*60)
        print("Generated files:")
        print("- VGG16_Model_Visualization.html (main report)")
        print("- vgg16_architecture.png (architecture diagram)")
        print("- workflow_diagram.png (system workflow)")
        print("- data_flow_diagram.png (data transformations)")
        print("- model_summary_visualization.png (model details)")
        print("\nOpen 'VGG16_Model_Visualization.html' in your browser to view the complete visualization!")

    except Exception as e:
        print(f"Error during visualization creation: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()