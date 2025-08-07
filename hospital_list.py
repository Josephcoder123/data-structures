# Hospital Ward Management List - Ordered collections for patient beds
# Ward 4A Patient Beds (Ordered by proximity to nurses' station)
ward_4a = ["Bed1: Robert", "Bed2: Fatima", "Bed3: James"]

# New admission
ward_4a.append("Bed4: Aisha")
ward_4a.insert(2,"Bed6: Mbugua")
print("Ward 4A after insertion:", ward_4a)  
ward_4a.insert(1,"Bed5: Liam") # Adding a new bed
ward_4a.append("Bed5: Kaminji")
print("Ward 4A:", ward_4a)
# Output: ['Bed1: Robert', 'Bed2: Fatima', 'Bed3: James', 'Bed4: Aisha']

# Discharge patient
discharged = ward_4a.pop(1)
print(f"Discharged: {discharged} → Remaining: {ward_4a}")  
discharged= ward_4a.pop(5)
print(f"Discharged: {discharged} → Remaining: {ward_4a}") 
discharged= ward_4a.pop(-1)
print(f"Discharged: {discharged} → Remaining: {ward_4a}") 