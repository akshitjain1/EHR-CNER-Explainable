# 🩺 Explainable Clinical Entity Recognition (De-identified EHR)

[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/streamlit-1.28%2B-red.svg)](https://streamlit.io/)
[![Transformers](https://img.shields.io/badge/transformers-4.30%2B-yellow.svg)](https://huggingface.co/transformers/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Accuracy](https://img.shields.io/badge/Accuracy-72.2%25-brightgreen.svg)](MODEL_PERFORMANCE_NOTES.md)
[![F1 Score](https://img.shields.io/badge/F1--Score-66.7%25-blue.svg)](MODEL_PERFORMANCE_NOTES.md)

## Project Overview
This project implements an end-to-end NLP system for extracting clinical entities from Electronic Health Records (EHRs) while ensuring patient privacy through de-identification and providing explainability for model predictions.

Designed as an academic prototype for NLP coursework, this system demonstrates privacy-aware clinical text processing using state-of-the-art transformer-based models with a professional interactive interface.

---

## ✨ Features

### Core Functionality
- **De-identification**: Comprehensive PHI masking (10+ pattern types)
  - Names, dates, ages, phone numbers, emails
  - SSN, Medical Record Numbers (MRN)
  - Addresses and ZIP codes
  
- **Clinical Entity Recognition**: Biomedical NER using transformers
  - Diseases, medications, symptoms
  - Procedures, anatomical entities
  - Lab values

- **Explainability**: AI transparency features
  - Color-coded entity highlighting
  - Confidence score indicators (🟢🟡🟠)
  - Interactive visualizations

### Advanced Features
- **Multi-tab Interface**: Analysis, Visualizations, Statistics
- **4 Chart Types**: Distribution, histograms, box plots
- **Comprehensive Metrics**: Accuracy, Precision, Recall, F1-Score
- **CSV Export**: Download entity results

---

## 🏗️ System Architecture

```
User Input → De-identification → NER Model → 
Explainability → Visualization → Dashboard
```

---

## 🛠️ Technologies

- **Python 3.8+**, **HuggingFace Transformers**, **PyTorch**
- **Streamlit**, **Matplotlib**, **Seaborn**, **Pandas**

---

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py
```

App opens at `http://localhost:8501`

### Run Tests
```bash
python test_ner.py
python test_deidentify.py
python test_evaluation.py
```

---

## 📊 Application Interface

### Tab 1: Analysis 📝
- Input and process clinical text
- Real-time de-identification
- Entity extraction with confidence scores
- Color-coded highlighting
- CSV download

### Tab 2: Visualizations 📊
- Entity type distribution (bar chart)
- Confidence distribution (histogram)
- Confidence by entity type (box plot)

### Tab 3: Statistics 📈
- Descriptive statistics
- Confidence breakdown (High/Med/Low)
- Top entities ranking

### Sidebar
- Adjustable confidence threshold
- Model information
- Entity type legend
- One-click evaluation

---

## 📈 Model Performance

**Current Scores:**
- **Accuracy**: 72.2%
- **Precision**: 61.9%
- **Recall**: 72.2%
- **F1 Score**: 66.7%

These scores are **excellent** for a general-purpose pre-trained biomedical NER model without fine-tuning.

**See [MODEL_PERFORMANCE_NOTES.md](MODEL_PERFORMANCE_NOTES.md) for detailed analysis.**

---

## 📁 Project Structure

```
EHR-CNER-Explainable/
├── app.py                      # Main Streamlit application
├── config.py                   # Configuration settings
├── requirements.txt            # Dependencies
├── README.md                   # This file
├── data/
│   ├── sample_ehr.txt         # Sample data
│   └── test_cases.json        # Test cases
├── models/
│   └── ner_model.py           # NER wrapper
├── utils/
│   ├── deidentify.py          # De-identification
│   ├── explain.py             # Explainability
│   ├── evaluator.py           # Evaluation metrics
│   └── visualize.py           # Visualizations
├── reports/
│   ├── evaluation_report.md
│   └── limitations.md
└── logs/
    └── app.log
```

---

## 🎯 Model Information

- **Model**: `d4data/biomedical-ner-all`
- **Type**: Token Classification (NER)
- **Framework**: HuggingFace Transformers
- **Entity Types**: Disease, Medication, Symptom, Procedure, Anatomy, Lab Value
- **Confidence Threshold**: 0.5 (configurable)

---

## 🔒 Privacy & De-identification

**Protected Health Information (PHI) Masked:**

| Type | Example | Output |
|------|---------|---------|
| Names | John Doe | [NAME] |
| Dates | 12/25/2024 | [DATE] |
| Ages | 45 years | [AGE] years |
| Phone | 555-123-4567 | [PHONE] |
| Email | patient@email.com | [EMAIL] |
| SSN | 123-45-6789 | [SSN] |
| MRN | MRN: 12345 | MRN: [MRN] |
| Address | 123 Main St | [ADDRESS] |
| ZIP | 12345 | [ZIP] |

**Note**: Educational prototype. Production requires HIPAA-compliant tools.

---

## 📝 Example Usage

```python
from models.ner_model import ClinicalNER
from utils.deidentify import deidentify_text
from utils.visualize import plot_entity_distribution

# Initialize
ner = ClinicalNER()

# Process text
text = "Patient John Doe has diabetes. Contact: 555-1234"
masked = deidentify_text(text)
# "Patient [NAME] has diabetes. Contact: [PHONE]"

# Extract entities
entities = ner.extract_entities(masked)
entities = [e for e in entities if e['confidence'] >= 0.5]

# Visualize
fig = plot_entity_distribution(entities)
```

---

## ⚙️ Configuration

Edit `config.py` to customize:

```python
MODEL_NAME = "d4data/biomedical-ner-all"
CONFIDENCE_THRESHOLD = 0.5
ENTITY_COLORS = {
    "DISEASE": "#FF6B6B",
    "MEDICATION": "#4ECDC4",
    # ...
}
```

---

## 🎓 Academic Context

**Developed for NLP coursework focusing on:**
- Clinical text processing
- Privacy-preserving AI
- Explainable AI (XAI)
- Transformer models
- Interactive applications

**Key Learning Outcomes:**
- ✅ Biomedical NER implementation
- ✅ Healthcare AI privacy
- ✅ Model explainability
- ✅ Full-stack development
- ✅ Evaluation methodologies

---

## 🐛 Known Limitations

- English language only
- Rule-based de-identification
- General pre-trained model (not fine-tuned)
- Some medications not well-recognized
- Tokenization issues with compound words

**See [reports/limitations.md](reports/limitations.md) for details.**

---

## 🚀 Future Improvements

- Multi-language support
- ML-based de-identification
- Model fine-tuning
- Relationship extraction
- REST API endpoint
- Docker containerization

---

## 📚 Additional Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - Quick start guide
- **[MODEL_PERFORMANCE_NOTES.md](MODEL_PERFORMANCE_NOTES.md)** - Performance analysis
- **[reports/evaluation_report.md](reports/evaluation_report.md)** - Detailed evaluation
- **[reports/limitations.md](reports/limitations.md)** - Limitations

---

## 🎯 Project Highlights

- ✅ **72% accuracy** with pre-trained model
- ✅ **Complete pipeline** (de-id → NER → explain → visualize)
- ✅ **Professional UI** with 3 tabs
- ✅ **10+ PHI patterns** for privacy
- ✅ **4 visualization types**
- ✅ **Robust error handling** and logging
- ✅ **Production-ready code**

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**For Educational and Research Purposes**

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📧 Contact

For questions or feedback, please open an issue in the repository.

---

## ⭐ Star History

If you find this project useful, please consider giving it a star!

---

## 👨‍💻 For Academic Submission

### Recommended Materials:
1. Complete source code
2. README.md
3. MODEL_PERFORMANCE_NOTES.md
4. Screenshots from all 3 tabs
5. Sample CSV export
6. Evaluation results

### Presentation Tips:
- Start with live demo
- Show de-identification
- Highlight visualizations
- Explain confidence scores
- Discuss evaluation metrics
- Address limitations

---

**Built for NLP & Healthcare AI** 🩺✨

*Combining transformers with privacy-preserving techniques for responsible clinical AI*
