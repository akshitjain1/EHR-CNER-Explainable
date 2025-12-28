import os

# Model Configuration
MODEL_NAME = "d4data/biomedical-ner-all"
CONFIDENCE_THRESHOLD = 0.5  # Lowered from 0.6 for better recall

# File Paths
DATA_DIR = "data"
SAMPLE_EHR_PATH = os.path.join(DATA_DIR, "sample_ehr.txt")
TEST_CASES_PATH = os.path.join(DATA_DIR, "test_cases.json")
REPORTS_DIR = "reports"

# Logging Configuration
LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "app.log")
LOG_LEVEL = "INFO"

# Visualization Settings
FIGURE_SIZE = (10, 6)
COLOR_PALETTE = "viridis"

# Entity Label Colors (for visualization)
ENTITY_COLORS = {
    "DISEASE": "#FF6B6B",
    "MEDICATION": "#4ECDC4",
    "SYMPTOM": "#FFE66D",
    "PROCEDURE": "#95E1D3",
    "ANATOMY": "#F38181",
    "LAB_VALUE": "#AA96DA",
    "DEFAULT": "#C7CEEA"
}
