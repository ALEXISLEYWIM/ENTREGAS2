import pandas as pd
nombres=pd.Series(['pepe','aldo','kyti'])
notas=pd.Series([15,20,3])

boleta=pd.DataFrame({
    'nombres':nombres,
    'notas':notas
})
#boleta sirve para agregar columnas
boleta['Cursos']=pd.Series(['PHP','PYTHON','JAVA'])
# Acceder a la columna 'nombres' de la DataFrame boleta
#boleta ['nombres']
#print(boleta.nombres)
#es esto de boleta sirve para sumar una columna
#boleta['puntostotal']=boleta['notas']+3
boleta['puntostotal']=boleta.notas+3
print(boleta)
