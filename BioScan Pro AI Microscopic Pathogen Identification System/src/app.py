import os
from flask import Flask, render_template, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image
import io

# '../templates' ka matlab hai aik folder piche ja kar templates dhoondo
app = Flask(__name__, template_folder='../templates',static_folder='../static')

# Model Setup
MODEL_PATH = r'D:\AI-ENV\BioScan Pro AI Microscopic Pathogen Identification System\models\DIBaS_ResNet50_Final.keras'
IMG_SIZE = 192
model = tf.keras.models.load_model(MODEL_PATH)
preprocess_input = tf.keras.applications.resnet50.preprocess_input

CLASS_NAMES = [
    'Acinetobacter.baumanii', 'Actinetobacter.israeli', 'Bacteroides.fragilis',
    'Bifidobacterium.spp', 'Candida.albicans', 'Clostridium.perfringens',
    'Enterococcus.faecalis', 'Enterococcus.faecium', 'Escherichia.coli',
    'Fusobacterium', 'Lactobacillus.casei', 'Lactobacillus.crispatus',
    'Lactobacillus.delbrueckii', 'Lactobacillus.gasseri', 'Lactobacillus.jehnsenii',
    'Lactobacillus.johnsonii', 'Lactobacillus.paracasei', 'Lactobacillus.plantarum',
    'Lactobacillus.reuteri', 'Lactobacillus.rhamnosus', 'Lactobacillus.salivarius',
    'Listeria.monocytogenes', 'Micrococcus.spp', 'Neisseria.gonorrhoeae',
    'Porfyromonas.gingivalis', 'Propionibacterium.acnes', 'Proteus',
    'Pseudomonas.aeruginosa', 'Staphylococcus.aureus', 'Staphylococcus.epidermidis',
    'Staphylococcus.saprophiticus', 'Streptococcus.agalactiae', 'Veionella'
]

BACTERIA_INFO = {
    "Propionibacterium.acnes": "Main cause of acne/pimples. Solution: Use skin gels like Benzoyl Peroxide.",
    "Escherichia.coli": "Commonly causes stomach upset. Solution: Practice good food safety.",
    # ... Baki info yahan add karein
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'})
    
    file = request.files['file']
    img = Image.open(io.BytesIO(file.read())).convert('RGB')
    img = img.resize((IMG_SIZE, IMG_SIZE))
    
    img_array = np.array(img)
    img_array = preprocess_input(img_array.astype(np.float32))
    img_array = np.expand_dims(img_array, axis=0)

    preds = model.predict(img_array)[0]
    top_index = np.argsort(preds)[::-1][0]
    
    label = CLASS_NAMES[top_index]
    score = float(preds[top_index]) * 100
    solution = BACTERIA_INFO.get(label, "Consult a specialist for detailed diagnosis.")

    return jsonify({
        'label': label,
        'confidence': f"{score:.2f}",
        'recommendation': solution
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)