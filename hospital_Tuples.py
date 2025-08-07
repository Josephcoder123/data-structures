#Immutable Hospital Layout -Fixed coordinates for critical stations
# Emergency Exit Locations (Floor, X, Y)
emergency_exits = (
    ("Main Lobby", 1, 12.5),
    ("ER Back", 1, 87.3),
    ("ICU Wing", 3, 45.0)
)

# Access data
print("Exit near ICU:", emergency_exits[2][0])  # ICU Wing
print("Exit near  Lobby:" , emergency_exits[0][0]) #Main Lobby
print("Exit near ICU Wing:" , emergency_exits[1][0]) #ICU Wing

# Try to modify (will fail)
try:
    emergency_exits[1] = ("Lab Zone", 2, 33.1)
except TypeError as e:
    print("Security Alert! ",) 
    # Output: 'tuple' object does not support item assignment