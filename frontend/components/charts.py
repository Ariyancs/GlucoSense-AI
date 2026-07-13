import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# =========================================================
# PIE CHART
# =========================================================

def risk_distribution(df: pd.DataFrame):

    if df.empty:

        return

    low = (df["glucose"] < 100).sum()

    moderate = (
        (df["glucose"] >= 100)
        &
        (df["glucose"] < 140)
    ).sum()

    high = (
        df["glucose"] >= 140
    ).sum()

    pie_df = pd.DataFrame({

        "Risk":[
            "Low",
            "Moderate",
            "High"
        ],

        "Count":[
            low,
            moderate,
            high
        ]

    })

    fig = px.pie(
        pie_df,
        names="Risk",
        values="Count",
        hole=.45,
        title="Risk Distribution",
    )

    fig.update_layout(
        template="plotly_white",
        height=420,
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


# =========================================================
# GAUGE
# =========================================================

def glucose_gauge(value: float):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=value,

            number={"suffix":" mg/dL"},

            title={
                "text":"Average Blood Glucose"
            },

            gauge={

                "axis":{"range":[0,250]},

                "bar":{"color":"#2563eb"},

                "steps":[

                    {
                        "range":[0,100],
                        "color":"#DCFCE7"
                    },

                    {
                        "range":[100,140],
                        "color":"#FEF3C7"
                    },

                    {
                        "range":[140,250],
                        "color":"#FEE2E2"
                    }

                ]

            }

        )

    )

    fig.update_layout(

        template="plotly_white",

        height=400

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )


# =========================================================
# TIMELINE
# =========================================================

def timeline(df: pd.DataFrame):

    if df.empty:

        return

    fig = px.scatter(

        df,

        x="created_at",

        y="glucose",

        size="glucose",

        color="glucose",

        color_continuous_scale="Blues",

        title="Prediction Timeline",

    )

    fig.update_layout(

        template="plotly_white",

        height=450

    )

    st.plotly_chart(

        fig,

        use_container_width=True

    )