# Rice Variety Classification using Deep CNN & Transfer Learning

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.0%2B-orange.svg)](https://www.tensorflow.org/)
[![Kaggle](https://img.shields.io/badge/Kaggle-Notebook-info.svg)](https://www.kaggle.com/code/basaktamer/rice-variety-classification-cnn-tl)

## 📌 Project Overview
Automated grain classification is vital for quality control in the food industry. This project utilizes **Deep Learning** to classify 75,000 high-resolution images of five major rice varieties. The challenge lies in identifying subtle morphological differences—such as grain length, width, and curvature—that distinguish one variety from another.

## 📊 Dataset Information
- **Source:** [Rice Image Dataset - Kaggle](https://www.kaggle.com/datasets/muratkokludataset/rice-image-dataset)
- **Scale:** 75,000 images (15,000 images per variety).
- **Classes:**
  1. **Arborio**: Short, fat grains used for risotto.
  2. **Basmati**: Long, slender grains.
  3. **Ipsala**: Medium-length, uniform Turkish variety.
  4. **Jasmine**: Long-grain, aromatic variety.
  5. **Karacadag**: Distinctly shaped Turkish local variety.

## 🛠️ Technical Workflow
1. **Data Pipeline:** - Managed a large-scale image dataset using `ImageDataGenerator`.
   - Performed image resizing to optimize training speed while maintaining morphological features.
2. **Architecture Design:**
   - **Deep Custom CNN:** Developed a robust architecture featuring **5 Convolutional Layers** and **3 Pooling Layers** to learn granular spatial patterns.
   - **Transfer Learning:** Evaluated pre-trained models including **VGG16** and **ResNet** to benchmark against the custom architecture.
3. **Evaluation:** - Achieved near-perfect classification accuracy.
   - Used **Confusion Matrices** to verify that slender varieties (like Basmati vs. Jasmine) were not being confused.

## 🚀 Key Insights
- **Spatial Feature Extraction:** The custom 5-layer CNN proved highly effective at distinguishing between grains that appear identical to the untrained eye.
- **Scalability:** The pipeline was designed to handle high-volume data efficiently, making it suitable for industrial quality control applications.

## 📂 Repository Structure
- `Rice_Variety_Classification.ipynb`: Full training notebook.
- `.gitattributes`: Configuration for Git LFS management.
- `README.md`: Documentation.

---
**Author:** Basak Tamer  
**Part of:** 41-Project Data Science Portfolio