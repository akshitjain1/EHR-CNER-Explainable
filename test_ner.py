from utils.deidentify import deidentify_text
from models.ner_model import ClinicalNER

with open("data/sample_ehr.txt", "r") as f:
    ehr_text = f.read()

masked_text = deidentify_text(ehr_text)

ner = ClinicalNER()
entities = ner.extract_entities(masked_text)

print("\n==== EXTRACTED CLINICAL ENTITIES ====\n")
for ent in entities:
    print(f"Entity: {ent['text']}")
    print(f"Type: {ent['label']}")
    print(f"Confidence: {ent['confidence']}")
    print("-" * 30)
