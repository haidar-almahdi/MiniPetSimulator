from pet import Pet

my_pet = Pet("Fluffy", 50)

print("--- Testing feed_pet ---")
my_pet.feed_pet()
print("Energy level:", my_pet.energy_level)

print("--- Testing play_with_pet ---")
my_pet.play_with_pet()
print("Energy level:", my_pet.energy_level)
