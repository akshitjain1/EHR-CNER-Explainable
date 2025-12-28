from utils.deidentify import deidentify_text

with open("data/sample_ehr.txt", "r") as f:
    ehr_text = f.read()

masked = deidentify_text(ehr_text)

print("==== ORIGINAL ====\n")
print(ehr_text)

print("\n==== DE-IDENTIFIED ====\n")
print(masked)
