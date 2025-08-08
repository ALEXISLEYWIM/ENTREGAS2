import pandas as pd
empleados=pd.read_csv('empleados.csv')
empleados['HORAS']=pd.Series([7,7,8,8,9,10,7,9,7,6])
empleados['MESES']=pd.Series([8,8,8,8,8,8,8,8,8,8,8])
empleados['TOTAL DE MESES']=empleados.HORAS*empleados.MESES
empleados['sueldo']=empleados.Salario*empleados.MESES
#reportes es aparte de los demas
#REPORTES=empleados.groupby('Departamento')['Salario'].sum()
print(empleados)







