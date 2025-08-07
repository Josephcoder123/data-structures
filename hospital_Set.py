#Equipment Tracking & Sterilization -Unique items for contamination control
# Sterilized equipment sets
sterile_lab_equipment = {"Microscope", "Centrifuge", "Pipettes"}
sterile_er_equipment = {"Stethoscope", "Defibrillator", "Sutures"}

# Contaminated items
contaminated = {"Defibrillator", "Sutures", "Scalpel"}

# Sterilize ER equipment
sterile_er_equipment -= contaminated
print("Sterile ER Equipment:", sterile_er_equipment)  

sterile_lab_equipment -= contaminated
print("sterile Lab Equipment:", sterile_lab_equipment) 

# Combine all sterile tools
all_sterile = sterile_lab_equipment | sterile_er_equipment
print("All Sterile Equipment:", all_sterile)  

all_contaminated =contaminated | contaminated
print("All contaminated:" ,  all_contaminated)
print("Contaminated items:", all_contaminated)