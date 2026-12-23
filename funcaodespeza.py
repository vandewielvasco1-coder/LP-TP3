import pandas as pd

df = pd.read_csv(r"C:\Users\vande\Downloads\obs-20261223214948.csv", encoding="latin1", sep=";")
piv = df.pivot(index="Período de referência", columns="# Série", values="Valor").reset_index()
piv.to_csv(r"C:\Users\vande\Downloads\pib_pivot.csv", index=False)
print("FEITO! Colunas:")
for i, c in enumerate(piv.columns):
    print(f"[{i}] {c}")
    
    


        
 
    
 
    
 


    


