import plotly.express as px
import streamlit as st

def line_chart(df, x_col, y_col, title):

    fig = px.line(
        df,
        x=x_col,
        y=y_col,
        title=title
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


def bar_chart(df, x_col, y_col, title):

    fig = px.bar(
        df,
        x=x_col,
        y=y_col,
        title=title
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )