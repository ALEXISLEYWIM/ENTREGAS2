#Análisis de datos financieros con Pandas y Numpy

import pandas as pd
import numpy as np
import seaborn as sb
ventas=pd.read_csv('ventas.csv', parse_dates=['fecha'])
print (ventas.head())


# Predicción de tendencias de mercado con Scikit-learn

from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression


ventas=pd.read_csv('ventas.csv', parse_dates=['fecha'])
ventas['Media_movil']=ventas['ventas'].rolling(window=3).mean()
ventas['Tendencia']=np.where(ventas['ventas']>ventas['Media_movil'] 1,0)

ventas.dropna(inplace=True)
print(ventas[['fecha','ventas','Media_movil','Tendencia']])
print (ventas.head)

x=ventas[['marca','precio maximo','precio minimo']].values
y=ventas['Tendencia'].values

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

modelo = LogisticRegression()
modelo.fit(x_train, y_train)
y_pred = modelo.predict(x_test)

#matplotlib
import matplotlib.pyplot as plt
resultados=pd.DataFrame('ventas.csv',parse_dates=['fecha'])

plt.figure(figsize=(12,6))
plt.plot(resultados['fecha'],resultados['real'],'.0-', label='real',color='blue')
plt.plot(resultados['fecha'], resultados['predicho'], 'x--',label='predicho', color='orange')
plt.title('Tendencia real vs la predichas (1=aumenta, 0=deciende)')
plt.legend()
plt.show()


#REDES NEURONALES
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

modelo_nn= sequential([
    Dense(8,activation='relu',input_shape=(x_train.sahpe[1],)),
    Dense(1,activation='sigmoid')
])
modelo_nn.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)
modelo_nn.summary()

history = modelo_nn.fit(
    x_train, y_train,
    epochs=50,
    batch_size=4,
    validation_split=0.2,
    verbose=1
)







