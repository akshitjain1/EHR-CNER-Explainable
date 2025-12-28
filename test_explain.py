from utils.deidentify import deidentify_text
from models.ner_model import ClinicalNER
from utils.explain import highlight_entities

with open("data/sample_ehr.txt", "r") as f:
    text = f.read()

masked = deidentify_text(text)

ner = ClinicalNER()
entities = ner.extract_entities(masked)

explained_text = highlight_entities(masked, entities)

print("\n==== EXPLAINABLE OUTPUT ====\n")
print(explained_text)
