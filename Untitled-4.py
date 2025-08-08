import numpy as np
import pandas as pd

alumnos=pd.DataFrame({
    'id':[1,2,3],
    'nombre':['A','B','C']
})

notas=pd.DataFrame({
    'id':[1,2,3],
    'nota':[10,20,15]
})

boleta=pd.merge( alumnos, notas, on='id', how='inner')


boleta['estado']=np.where(boleta.nota>12,'A','C')
print(boleta)



