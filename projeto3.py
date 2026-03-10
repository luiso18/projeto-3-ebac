import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from dash import Dash, html, dcc

df = pd.read_csv('ecommerce_estatistica.csv')

#histograma
fig1 = px.histogram(df, x='Nota', nbins=30, title='Distribuição Nota')


#-Gráfico de dispersão
fig2= px.scatter(df, x='Desconto', y='Desconto', color='Desconto', hover_data=['Desconto'])
fig2.update_layout(title='Desconto vs Desconto',xaxis_title='Desconto',yaxis_title='Desconto')


#mapa de calor
corr = df[['Nota_MinMax','N_Avaliações_MinMax','Desconto_MinMax','Preço_MinMax']].corr()
fig3 = px.imshow(corr,text_auto=True,color_continuous_scale='RdBu',title='Mapa de Calor - Correlação')


#grafico barra
fig4 = px.bar(df, x="Marca", y="Preço", color="Qtd_Vendidos", barmode="group", color_discrete_sequence=px.colors.qualitative)
fig4.update_layout(
title='Marca/Preço e Qtd_Vendidos',xaxis_title='Marca',yaxis_title='Preço',legend_title='Qtd_Vendidos',plot_bgcolor='rgba(222, 255, 253, 1)',paper_bgcolor='rgba(186, 245, 241, 1)')
fig5 = px.pie(df, names='Qtd_Vendidos', color='Qtd_Vendidos', hole=0.2, color_discrete_sequence=px.colors.sequential.RdBu)


# gráfico de densidade
fig6 = px.density_contour(df,x='Preço',y='Preço',title='Densidade de preço ')


#grafico de regressao
fig7 = px.scatter( df, x="Nota_MinMax", y="N_Avaliações_MinMax",trendline="ols",title="Regressão - Nota_MinMax/N_Avaliações_MinMax")

app = Dash(__name__)

app.layout = html.Div([
dcc.Graph(figure=fig1),
dcc. Graph(figure=fig2),
dcc. Graph(figure=fig3),
dcc.Graph(figure=fig4),
dcc.Graph(figure=fig5),
dcc.Graph(figure=fig6),
dcc.Graph(figure=fig7),

])

app.run(debug=True, port=8051)

