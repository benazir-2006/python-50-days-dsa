d1 = {"bangle": 120, "ring": 80}
d2 = {"ring": 100, "jhumka": 250}
merged = d1.copy()
merged.update(d2)
print("Merged dict:", merged)  
print("Original d1:", d1)      
d1.update(d2)
print("Updated d1:", d1)      

