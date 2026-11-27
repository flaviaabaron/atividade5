import pandas as pd
import plotly.express as px
import streamlit as st

df = pd.read_csv('WHO_time_series.csv')

st.set_page_config(page_title='dashcovid2', layout='wide')

st.title('Dashcovid 2 : Teste')

df['Date_reported'] = pd.to_datetime(df['Date_reported'])

fig1 = px.line(df, x=['Date_reported'], y="Cumulative_cases", color='Country')
fig1.show()

st.plotly_chart(fig1, use_container_width=True)
