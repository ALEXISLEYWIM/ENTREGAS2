import pandas as pd
ALUMNOS=pd.Series(['MARIBEL','JUAN','PEPITO'])
NOTA1=pd.Series([12,20,2])
NOTA2=pd.Series([11,3,11])
NOTA3=pd.Series([13,14,15])
libreta=pd.DataFrame({
    'ALUMNOS':ALUMNOS,
    'NOTA1':NOTA1,
    'NOTA2':NOTA2,
    'NOTA3':NOTA3,

})
libreta['Final']=pd.Series((NOTA1+NOTA2+NOTA3)/3)
print(libreta)