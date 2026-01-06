<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/TensorFlow-2.x-orange?style=for-the-badge&logo=tensorflow&logoColor=white" alt="TensorFlow">
  <img src="https://img.shields.io/badge/Flask-2.x-lightgrey?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/Accuracy-97.77%25-success?style=for-the-badge" alt="Accuracy">
</p>

# 🔬 BioScan Pro AI - Microscopic Pathogen Identification System

An advanced AI-powered diagnostic tool for identifying bacterial pathogens from microscopy images using deep learning. Built with a fine-tuned **ResNet50** architecture achieving **97.77% accuracy** on the DIBaS (Digital Images of Bacteria Species) dataset.

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Model Architecture](#-model-architecture)
- [Dataset](#-dataset)
- [Performance Metrics](#-performance-metrics)
- [Supported Bacteria Species](#-supported-bacteria-species)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [API Reference](#-api-reference)
- [Future Enhancements](#-future-enhancements)
- [Contributing](#-contributing)
- [License](#-license)
- [Acknowledgments](#-acknowledgments)

---

## 🎯 Overview

**BioScan Pro AI** is a medical-grade diagnostic web application designed to assist healthcare professionals and researchers in rapidly identifying bacterial pathogens from microscopy images. The system leverages state-of-the-art deep learning techniques with transfer learning to provide accurate, real-time bacterial classification.

### Key Highlights:
- 🧠 **Deep Learning Model**: Fine-tuned ResNet50 with custom classification head
- 📊 **High Accuracy**: 97.77% overall accuracy across 33 bacteria species
- ⚡ **Real-time Inference**: GPU-accelerated predictions in milliseconds
- 🎨 **Modern UI**: Glassmorphism design with responsive layout
- 🏥 **Clinical Recommendations**: AI-generated treatment suggestions

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Multi-Species Classification** | Identifies 33 different bacterial species |
| **Confidence Scoring** | Provides probability scores for predictions |
| **Clinical Protocols** | Suggests treatment recommendations |
| **Drag & Drop Upload** | Easy image uploading interface |
| **Real-time Processing** | Instant analysis results |
| **Responsive Design** | Works on desktop and mobile devices |
| **GPU Acceleration** | TensorFlow GPU support for fast inference |

---

## 🧠 Model Architecture

The system uses a **ResNet50** backbone pre-trained on ImageNet, with a custom classification head optimized for bacterial image classification.

```
┌─────────────────────────────────────────────────────────┐
│                    INPUT IMAGE                          │
│                   (192 x 192 x 3)                       │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│              ResNet50 BACKBONE                          │
│         (Pre-trained on ImageNet)                       │
│     • 50 Convolutional Layers                          │
│     • Skip Connections                                  │
│     • Batch Normalization                              │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│           CUSTOM CLASSIFICATION HEAD                    │
│     • Global Average Pooling                           │
│     • Dense Layer (256 units, ReLU)                    │
│     • Dropout (0.5)                                    │
│     • Dense Layer (33 units, Softmax)                  │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                 OUTPUT PREDICTION                       │
│            33 Bacterial Species Classes                 │
└─────────────────────────────────────────────────────────┘
```

### Training Configuration:
- **Optimizer**: Adam with learning rate scheduling
- **Loss Function**: Categorical Cross-Entropy
- **Input Size**: 192×192 pixels
- **Data Augmentation**: Rotation, flipping, zoom, brightness adjustment
- **Transfer Learning**: ImageNet pre-trained weights, fine-tuned on DIBaS

---

## 📊 Dataset

This project uses the **DIBaS (Digital Images of Bacteria Species)** dataset, a comprehensive collection of microscopy images captured using various staining techniques.

| Property | Value |
|----------|-------|
| **Source** | DIBaS Dataset |
| **Total Images** | ~36,000 samples |
| **Classes** | 33 bacterial species |
| **Image Type** | RGB Microscopy |
| **Resolution** | Various (resized to 192×192) |
| **Staining Methods** | Gram staining, differential staining |

### Data Split:
- **Training**: 80%
- **Validation**: 10%
- **Testing**: 10%

---

## 📈 Performance Metrics

The model achieves excellent performance across all metrics:

| Metric | Score |
|--------|-------|
| **Overall Accuracy** | 97.77% |
| **Macro Precision** | 97.73% |
| **Macro Recall** | 97.72% |
| **Macro F1-Score** | 97.71% |
| **Weighted F1-Score** | 97.77% |

### Per-Class Performance (Selected):

| Species | Precision | Recall | F1-Score |
|---------|-----------|--------|----------|
| Lactobacillus.johnsonii | 99.91% | 99.81% | 99.86% |
| Fusobacterium | 99.60% | 99.60% | 99.60% |
| Porphyromonas.gingivalis | 99.76% | 99.76% | 99.76% |
| Listeria.monocytogenes | 99.83% | 99.41% | 99.62% |
| Bifidobacterium.spp | 99.43% | 99.19% | 99.31% |
| Veionella | 99.91% | 99.47% | 99.69% |

---

## 🦠 Supported Bacteria Species

The system can identify the following **33 bacterial species**:

<details>
<summary><strong>Click to expand full species list</strong></summary>

| # | Species Name | Category |
|---|--------------|----------|
| 1 | Acinetobacter baumanii | Gram-negative |
| 2 | Actinomyces israeli | Gram-positive |
| 3 | Bacteroides fragilis | Gram-negative |
| 4 | Bifidobacterium spp | Gram-positive |
| 5 | Candida albicans | Fungus |
| 6 | Clostridium perfringens | Gram-positive |
| 7 | Enterococcus faecalis | Gram-positive |
| 8 | Enterococcus faecium | Gram-positive |
| 9 | Escherichia coli | Gram-negative |
| 10 | Fusobacterium | Gram-negative |
| 11 | Lactobacillus casei | Gram-positive |
| 12 | Lactobacillus crispatus | Gram-positive |
| 13 | Lactobacillus delbrueckii | Gram-positive |
| 14 | Lactobacillus gasseri | Gram-positive |
| 15 | Lactobacillus jehnsenii | Gram-positive |
| 16 | Lactobacillus johnsonii | Gram-positive |
| 17 | Lactobacillus paracasei | Gram-positive |
| 18 | Lactobacillus plantarum | Gram-positive |
| 19 | Lactobacillus reuteri | Gram-positive |
| 20 | Lactobacillus rhamnosus | Gram-positive |
| 21 | Lactobacillus salivarius | Gram-positive |
| 22 | Listeria monocytogenes | Gram-positive |
| 23 | Micrococcus spp | Gram-positive |
| 24 | Neisseria gonorrhoeae | Gram-negative |
| 25 | Porphyromonas gingivalis | Gram-negative |
| 26 | Propionibacterium acnes | Gram-positive |
| 27 | Proteus | Gram-negative |
| 28 | Pseudomonas aeruginosa | Gram-negative |
| 29 | Staphylococcus aureus | Gram-positive |
| 30 | Staphylococcus epidermidis | Gram-positive |
| 31 | Staphylococcus saprophiticus | Gram-positive |
| 32 | Streptococcus agalactiae | Gram-positive |
| 33 | Veionella | Gram-negative |

</details>

---

## 🚀 Installation

### Prerequisites

- Python 3.8+
- NVIDIA GPU with CUDA support (recommended)
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/BioScan-Pro-AI.git
cd BioScan-Pro-AI
```

### Step 2: Create Virtual Environment (Optional but Recommended)

```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the Pre-trained Model

The model file (`DIBaS_ResNet50_Final.keras`) should be placed in the `models/` directory. If not included in the repository due to size limitations, download it from:

> **Note**: Due to the large model size (~223 MB), it may be hosted on external storage like Google Drive or Hugging Face.

---

## 💻 Usage

### Running the Web Application

1. Navigate to the source directory:
```bash
cd src
```

2. Start the Flask server:
```bash
python app.py
```

3. Open your browser and go to:
```
http://localhost:5000
```

### Using the Application

1. **Upload Image**: Click on the upload zone or drag & drop a microscopy image
2. **Run Analysis**: Click the "RUN AI DIAGNOSIS" button
3. **View Results**: See the identified species, confidence score, and clinical recommendations

### API Usage

You can also use the prediction API directly:

```python
import requests

url = "http://localhost:5000/predict"
files = {"file": open("path/to/microscopy_image.jpg", "rb")}
response = requests.post(url, files=files)
print(response.json())
```

---

## 📁 Project Structure

```
BioScan-Pro-AI/
├── 📂 data/
│   └── 📂 DIBaS/                   # Dataset directory
│       ├── 📂 Acinetobacter.baumanii/
│       ├── 📂 Escherichia.coli/
│       └── ... (33 species folders)
│
├── 📂 models/
│   └── 🧠 DIBaS_ResNet50_Final.keras   # Trained model (223 MB)
│
├── 📂 src/
│   ├── 🐍 app.py                    # Flask web application
│   ├── 📓 notebook.ipynb            # Training notebook
│   ├── 📊 Bacteria_Classification_Report.csv
│   └── 🖼️ Confusion_Matrix_Full.png
│
├── 📂 static/
│   └── 🖼️ background.jpeg           # UI background image
│
├── 📂 templates/
│   └── 📄 index.html                # Main UI template
│
├── 📄 README.md                     # This file
├── 📄 requirements.txt              # Python dependencies
├── 📄 .gitignore                    # Git ignore rules
└── 📄 LICENSE                       # MIT License
```

---

## 🖼️ Screenshots

### Main Dashboard
The application features a modern glassmorphism design with intuitive controls.

### Analysis Results
Real-time bacterial identification with confidence scores and clinical recommendations.

---

## 🔌 API Reference

### Prediction Endpoint

**POST** `/predict`

**Request:**
- Content-Type: `multipart/form-data`
- Body: `file` (image file)

**Response:**
```json
{
    "label": "Escherichia.coli",
    "confidence": "98.54",
    "recommendation": "Commonly causes stomach upset. Solution: Practice good food safety."
}
```

**Error Response:**
```json
{
    "error": "No file uploaded"
}
```

---

## 🔮 Future Enhancements

- [ ] Add more bacterial species to the classification model
- [ ] Implement batch image processing
- [ ] Add user authentication and history tracking
- [ ] Deploy as cloud-based API service
- [ ] Mobile application development
- [ ] Integration with laboratory information systems (LIS)
- [ ] Enhanced clinical recommendations with antibiotic sensitivity
- [ ] Support for different microscopy techniques

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Style
- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add comments for complex logic

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **DIBaS Dataset** - Digital Images of Bacteria Species for training data
- **TensorFlow Team** - For the excellent deep learning framework
- **Flask Team** - For the lightweight web framework
- **ResNet Authors** - For the revolutionary residual network architecture

---

## 📧 Contact

For questions, suggestions, or collaborations, please open an issue or reach out through the repository.

---

<p align="center">
  <strong>Made with ❤️ for Healthcare Innovation</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Healthcare-AI-red?style=flat-square" alt="Healthcare AI">
  <img src="https://img.shields.io/badge/Open-Source-brightgreen?style=flat-square" alt="Open Source">
  <img src="https://img.shields.io/badge/Deep-Learning-blue?style=flat-square" alt="Deep Learning">
</p>
