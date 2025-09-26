COMORBID_PAIRS = [("E_1", "C_2")]

DISEASE_PAIRS = [("E11", "E_1"), ("I10", "C_2")]

def create_disease_comorbidities(comorbid_pairs, disease_pairs):
    # Build category mapping
    category_to_diseases = {}
    for disease_code, category in disease_pairs:
        category_to_diseases.setdefault(category, []).append(disease_code)
    
    # Use set for automatic deduplication
    comorbidities = set()
    
    for cat1, cat2 in comorbid_pairs:
        for disease1 in category_to_diseases.get(cat1, []):
            for disease2 in category_to_diseases.get(cat2, []):
                if disease1 != disease2:
                    # Use sorted tuple to ensure each pair appears only once
                    pair = tuple(sorted([disease1, disease2]))
                    comorbidities.add(pair)
    
    return list(comorbidities)

disease_comorbidities = create_disease_comorbidities(COMORBID_PAIRS, DISEASE_PAIRS)
print("Disease comorbidities:")
for disease1, disease2 in disease_comorbidities:
    print(f"  {disease1} <-> {disease2}")