#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🌿 Setup Dataset untuk Kaggle - Deteksi Penyakit Daun Singkong

Script ini membantu mengatur dataset di Kaggle untuk training model CNN.
Cocok untuk berbagai struktur dataset yang ada di Kaggle.

Author: AI Assistant
Date: 2025
"""

import os
import shutil
import random
from pathlib import Path
import pandas as pd

def explore_kaggle_datasets():
    """
    Explore semua dataset yang tersedia di Kaggle
    """
    print("🔍 Exploring Kaggle datasets...")
    print("=" * 50)

    kaggle_input = '/kaggle/input'
    if os.path.exists(kaggle_input):
        datasets = os.listdir(kaggle_input)
        print(f"📁 Found {len(datasets)} datasets:")
        for i, dataset in enumerate(datasets, 1):
            dataset_path = os.path.join(kaggle_input, dataset)
            print(f"{i}. {dataset}/")

            # Check if it's a directory and explore structure
            if os.path.isdir(dataset_path):
                items = os.listdir(dataset_path)
                if len(items) <= 10:  # Show all if not too many
                    for item in items[:5]:  # Show first 5
                        item_path = os.path.join(dataset_path, item)
                        if os.path.isdir(item_path):
                            print(f"   📁 {item}/")
                        else:
                            print(f"   📄 {item}")
                    if len(items) > 5:
                        print(f"   ... and {len(items)-5} more items")
                else:
                    print(f"   📊 {len(items)} items (too many to list)")
    else:
        print("❌ /kaggle/input not found!")
        print("💡 This script is designed for Kaggle environment")

    print()
    return datasets if 'datasets' in locals() else []

def find_cassava_datasets(datasets):
    """
    Cari dataset yang berkaitan dengan cassava/singkong
    """
    print("🌿 Looking for cassava-related datasets...")

    cassava_keywords = ['cassava', 'singkong', 'cassave', 'manioc', 'plant', 'leaf', 'disease']
    potential_datasets = []

    for dataset in datasets:
        dataset_lower = dataset.lower()
        if any(keyword in dataset_lower for keyword in cassava_keywords):
            potential_datasets.append(dataset)
            print(f"✅ Found potential cassava dataset: {dataset}")

    if not potential_datasets:
        print("⚠️ No cassava-related datasets found")
        print("💡 You can:")
        print("   1. Add cassava dataset to your Kaggle notebook")
        print("   2. Use plant disease datasets that include cassava")
        print("   3. Create synthetic dataset for demo")

    print()
    return potential_datasets

def analyze_dataset_structure(dataset_name):
    """
    Analisis struktur dataset yang dipilih
    """
    print(f"🔍 Analyzing dataset: {dataset_name}")
    print("=" * 50)

    dataset_path = f'/kaggle/input/{dataset_name}'

    if not os.path.exists(dataset_path):
        print(f"❌ Dataset {dataset_name} not found!")
        return None

    # Walk through directory structure
    structure = {}
    total_files = 0

    for root, dirs, files in os.walk(dataset_path):
        level = root.replace(dataset_path, '').count(os.sep)
        indent = '  ' * level
        folder_name = os.path.basename(root)

        # Count files by extension
        image_files = [f for f in files if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
        total_files += len(image_files)

        if folder_name:  # Not root
            structure[root] = {
                'level': level,
                'image_count': len(image_files),
                'subdirs': dirs,
                'total_subdirs': len(dirs)
            }

            print(f"{indent}📁 {folder_name}/")
            print(f"{indent}   📊 {len(image_files)} images, {len(dirs)} subdirectories")

            # Show sample files
            if image_files:
                for img in image_files[:3]:
                    print(f"{indent}   🖼️ {img}")
                if len(image_files) > 3:
                    print(f"{indent}   ... and {len(image_files)-3} more images")

    print(f"\n📊 Dataset Summary:")
    print(f"   Total images: {total_files}")
    print(f"   Total directories: {len(structure)}")

    return structure, total_files

def create_training_structure(dataset_name, structure):
    """
    Buat struktur training dari dataset yang ada
    """
    print("🏗️ Creating training structure...")
    print("=" * 50)

    # Define target classes
    target_classes = ['daun_sehat', 'bacterial_blight', 'brown_spot', 'green_mite', 'mosaic', 'bukan_daun_singkong']

    # Create directories
    base_dirs = ['train', 'val', 'test']
    for base_dir in base_dirs:
        for cls in target_classes:
            os.makedirs(f'dataset/{base_dir}/{cls}', exist_ok=True)

    print("✅ Training directories created")

    # Analyze existing structure and map to our classes
    dataset_path = f'/kaggle/input/{dataset_name}'
    mapping_suggestions = suggest_class_mapping(dataset_path, target_classes)

    print("\n🔄 Suggested class mapping:")
    for our_class, suggestions in mapping_suggestions.items():
        print(f"   {our_class}: {suggestions}")

    return mapping_suggestions

def suggest_class_mapping(dataset_path, target_classes):
    """
    Sarankan mapping dari struktur dataset ke target classes
    """
    mapping = {}

    # Common cassava disease names
    disease_mappings = {
        'daun_sehat': ['healthy', 'sehat', 'normal', 'good', 'fine'],
        'bacterial_blight': ['bacterial', 'blight', 'bacterial_blight', 'bacterialblight'],
        'brown_spot': ['brown', 'spot', 'brown_spot', 'brownspot'],
        'green_mite': ['green', 'mite', 'green_mite', 'greenmite', 'spider', 'pest'],
        'mosaic': ['mosaic', 'virus', 'viral', 'mosaic_virus'],
        'bukan_daun_singkong': ['other', 'non', 'not', 'unknown', 'background']
    }

    # Walk through dataset and find potential matches
    for root, dirs, files in os.walk(dataset_path):
        for dir_name in dirs:
            dir_lower = dir_name.lower()

            # Find best matches for each target class
            for target_class, keywords in disease_mappings.items():
                if any(keyword in dir_lower for keyword in keywords):
                    if target_class not in mapping:
                        mapping[target_class] = []
                    mapping[target_class].append(dir_name)

    # Fill empty mappings
    for target_class in target_classes:
        if target_class not in mapping:
            mapping[target_class] = []

    return mapping

def copy_dataset_with_mapping(dataset_name, mapping, split_ratios=(0.7, 0.2, 0.1)):
    """
    Copy dataset dengan mapping yang ditentukan
    """
    print("📋 Copying dataset with custom mapping...")
    print("=" * 50)

    dataset_path = f'/kaggle/input/{dataset_name}'
    train_ratio, val_ratio, test_ratio = split_ratios

    total_copied = 0

    for our_class, source_dirs in mapping.items():
        print(f"\n🌿 Processing class: {our_class}")

        # Collect all images for this class
        all_images = []

        for source_dir in source_dirs:
            source_path = os.path.join(dataset_path, source_dir)
            if os.path.exists(source_path):
                images = [os.path.join(source_path, f) for f in os.listdir(source_path)
                         if f.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp'))]
                all_images.extend(images)
                print(f"   📁 Found {len(images)} images in {source_dir}")

        if not all_images:
            print(f"   ⚠️ No images found for {our_class}")
            continue

        # Shuffle images
        random.shuffle(all_images)

        # Split
        n_total = len(all_images)
        n_train = int(n_total * train_ratio)
        n_val = int(n_total * val_ratio)
        n_test = n_total - n_train - n_val

        print(f"   📊 Total: {n_total} → Train: {n_train}, Val: {n_val}, Test: {n_test}")

        # Copy to respective directories
        splits = {
            'train': all_images[:n_train],
            'val': all_images[n_train:n_train+n_val],
            'test': all_images[n_train+n_val:]
        }

        for split_name, images in splits.items():
            for img_path in images:
                filename = f"{our_class}_{total_copied}.jpg"
                dst = f"dataset/{split_name}/{our_class}/{filename}"
                shutil.copy2(img_path, dst)
                total_copied += 1

    print(f"\n✅ Copied {total_copied} images total")
    return total_copied

def create_synthetic_dataset():
    """
    Buat dataset sintetis untuk demo jika tidak ada dataset nyata
    """
    print("🎨 Creating synthetic dataset for demonstration...")
    print("=" * 50)

    # This would create dummy images or use available images
    # For real implementation, you'd use image generation techniques

    print("💡 For real training, please provide actual cassava leaf images")
    print("   Recommended: 1000+ images per class")

    return 0

def generate_dataset_report():
    """
    Generate comprehensive dataset report
    """
    print("📊 Generating dataset report...")
    print("=" * 50)

    splits = ['train', 'val', 'test']
    classes = ['daun_sehat', 'bacterial_blight', 'brown_spot', 'green_mite', 'mosaic', 'bukan_daun_singkong']

    report = []
    report.append("📊 CASSAVA DISEASE DATASET REPORT")
    report.append("=" * 60)
    report.append(f"Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("")

    total_images = 0

    for split in splits:
        report.append(f"{split.upper()} SET:")
        split_total = 0

        for cls in classes:
            path = f'dataset/{split}/{cls}'
            if os.path.exists(path):
                count = len([f for f in os.listdir(path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                report.append(f"  {cls}: {count} images")
                split_total += count
            else:
                report.append(f"  {cls}: 0 images")

        report.append(f"  TOTAL {split.upper()}: {split_total} images")
        report.append("")
        total_images += split_total

    report.append(f"GRAND TOTAL: {total_images} images")
    report.append("=" * 60)

    # Recommendations
    report.append("\n💡 RECOMMENDATIONS:")
    if total_images < 1000:
        report.append("⚠️ Dataset size is small. Consider adding more images.")
    if total_images >= 10000:
        report.append("✅ Good dataset size for training.")

    min_class = min([len([f for f in os.listdir(f'dataset/train/{cls}') if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
                    for cls in classes if os.path.exists(f'dataset/train/{cls}')])
    if min_class < 100:
        report.append("⚠️ Some classes have very few images. Consider data augmentation.")

    # Save report
    with open('kaggle_dataset_report.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))

    print('\n'.join(report))
    print("\n✅ Report saved as 'kaggle_dataset_report.txt'")

    return total_images

def main():
    """
    Main function for Kaggle dataset setup
    """
    print("🌿 Cassava Disease Detection - Kaggle Dataset Setup")
    print("=" * 70)

    # Step 1: Explore available datasets
    datasets = explore_kaggle_datasets()

    if not datasets:
        print("❌ No datasets found. Please add cassava dataset to your Kaggle notebook.")
        return

    # Step 2: Find cassava-related datasets
    cassava_datasets = find_cassava_datasets(datasets)

    if not cassava_datasets:
        print("🔄 No cassava datasets found. Creating synthetic dataset for demo...")
        total_images = create_synthetic_dataset()
    else:
        # Use first cassava dataset found
        selected_dataset = cassava_datasets[0]
        print(f"🎯 Using dataset: {selected_dataset}")

        # Step 3: Analyze dataset structure
        structure, total_files = analyze_dataset_structure(selected_dataset)

        if total_files == 0:
            print("❌ No images found in dataset. Creating synthetic dataset...")
            total_images = create_synthetic_dataset()
        else:
            # Step 4: Create training structure
            mapping = create_training_structure(selected_dataset, structure)

            # Step 5: Copy with mapping
            total_images = copy_dataset_with_mapping(selected_dataset, mapping)

    # Step 6: Generate report
    if total_images > 0:
        generate_dataset_report()

        print("\n🎉 Dataset setup completed!")
        print(f"📊 Total images prepared: {total_images}")
        print("📁 Structure:")
        print("  dataset/train/     (70% of data)")
        print("  dataset/val/       (20% of data)")
        print("  dataset/test/      (10% of data)")
        print()
        print("🚀 Next steps:")
        print("1. Run training: import train_cassava_model; trainer = train_cassava_model.CassavaModelTrainer()")
        print("2. Train model: history = trainer.train_model()")
        print("3. Evaluate: trainer.evaluate_model(trainer.create_data_generators()[2])")

if __name__ == "__main__":
    main()