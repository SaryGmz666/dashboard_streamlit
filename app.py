import streamlit as st
import pandas as pd
import plotly.express as px
import datetime as dt

# fecha actual
day = dt.date.today()
year = day.year

# Info web
df_data = pd.read_csv(
    "https://raw.githubusercontent.com/gcastano/datasets/main/gapminder_data.csv"
)

options = df_data.columns[3:]

df_data_continent = df_data.groupby(["year", "continent"]).agg(
    {
        "fertility": "mean",
        "lifeExpectancy": "mean",
        "mean_house_income": "mean",
        "median_age_year": "mean",
        "population": "sum",
    }
)
df_data_continent = df_data_continent.reset_index()

# Interfaz streamlit
st.title("Datos por paises")

metric_filter = st.selectbox("Variable", options=options)

fig = px.line(
    df_data_continent,
    x="year",
    y=metric_filter,
    title=f"{metric_filter} per Continent",
    color="continent",
)
st.plotly_chart(fig, use_container_width=True)

if metric_filter == "population":
    fig2 = px.pie(
        df_data_continent[df_data_continent["year"] == year].sort_values(
            by=metric_filter, ascending=False
        ),
        names="continent",
        values=metric_filter,
        title=f"{metric_filter} por Continente {year}",
        color="continent",
    )

else:
    fig2 = px.bar(
        df_data_continent[df_data_continent["year"] == year].sort_values(
            by=metric_filter, ascending=False
        ),
        y="continent",
        x=metric_filter,
        title=f"{metric_filter} promedio por Continente {year}",
        color="continent",
    )

st.plotly_chart(fig2, use_container_width=True)
