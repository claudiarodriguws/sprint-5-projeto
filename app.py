

import pandas as pd
import plotly.express as px
import streamlit as st

df = pd.read_csv('vehicles.csv')

st.header('Análise de Anúncios de Carros')

criar_hist = st.checkbox('Criar histograma de preços')
if criar_hist:
    st.write('Histograma de preços dos carros')
    fig = px.histogram(df, x='price')
    st.plotly_chart(fig, use_container_width=True)

criar_scatter = st.checkbox('Criar gráfico de dispersão preço x quilometragem')
if criar_scatter:
    st.write('Preço x Quilometragem')
    fig2 = px.scatter(df, x='odometer', y='price')
    st.plotly_chart(fig2, use_container_width=True)