backpack = ["Sword", "Potion","Map"]
print("Backpack: ",backpack)

dimensions = (1920, 1080) #Screen size shouldn't change during gameplay

x = "Sheild"
backpack.append(x)
print("Backpack after Loot: ",backpack)

backpack.remove("Potion")
print("Backpack after using Item: ",backpack)

print("\nFinal backpack:", backpack)
print("Dimensions: ",dimensions)
