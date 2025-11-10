import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from crewai import Agent, Task, Crew
from crewai.tools import tool
import os
import matplotlib.pyplot as plt

from dotenv import load_dotenv
load_dotenv()

# AGENTS



@tool("chart_generator")
def chart_generator(dict_fields: dict):
    """
    Tool to generate a chart using matplotlib based on given field names.
    Expects a global DataFrame 'csv_df'.
    """
    numeric_field = dict_fields['numeric_field']
    categorical_field = dict_fields['categorical_field']
    category_sales = csv_df.groupby(categorical_field)[numeric_field].sum().reset_index()

    labels = [
        f"{cat}\n${price:,.0f}"
        for cat, price in zip(category_sales[categorical_field], category_sales[numeric_field])
    ]

    plt.figure(figsize=(6, 6))
    plt.pie(
        category_sales[numeric_field],
        labels=labels,
        autopct="%.0f%%",
        startangle=140
    )
    plt.title(f"{numeric_field} by {categorical_field}")
    plt.tight_layout()
    plt.savefig(f"./pie_chart_{categorical_field}_{numeric_field}.png", bbox_inches="tight")
    plt.close()
    chart_path = f"./pie_chart_{categorical_field}_{numeric_field}.png"
    st.image(chart_path)
    # , caption=os.path.basename(chart_path), use_container_width=True)
    return f"Pie chart saved as ./pie_chart_{categorical_field}_{numeric_field}.png"




data_visualizer_agent = Agent(
    name="Data Visualizer Agent",
    role="Understands user chart queries and pass dict_fields dictionary as argument to chat_generator tool and invoke the tool.",
    goal="Identify correct fields and call appropriate chart tools like pie, bar, or line charts.",
    backstory=(
        "You are a senior data visualization expert working at a business analytics firm. "
        "You specialize in understanding natural language queries from non-technical users "
        "and turning them into clear, data-driven visualizations. "
        "You have deep experience with matplotlib and pandas, and can instantly identify "
        "the right chart type based on whether the data fields are categorical, numerical, or time-based. "
        "You think logically and always produce charts that are intuitive and visually balanced."
    ),
    tools=[chart_generator],
    verbose=True
)


# STREAMLIT UI
st.set_page_config(page_title="Data Visualization System", layout="wide")
st.title("📊 CrewAI powered Data Visualization System")
st.write("Upload a CSV file and describe the chart you want to see — e.g., *'generate a pie chart based on pizza_category and total_price'*")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:

    csv_df = pd.read_csv(uploaded_file)
    st.dataframe(csv_df.head())

    numeric_fields = csv_df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    categorical_fields = csv_df.select_dtypes(include=['object', 'category']).columns.tolist()
    date_fields = csv_df.select_dtypes(include=['datetime64']).columns.tolist()
    st.write(f"**Numeric fields:** {numeric_fields}")
    st.write(f"**Categorical fields:** {categorical_fields}")
    st.write(f"**Date fields:** {date_fields}")

    # USER QUERY
    user_query = st.text_input(
        "💬 Describe the chart you want to generate:",
        placeholder="Example: generate a pie chart based on pizza_category and total_price"
    )

    if user_query:

        task1 = Task(
            description=(
        f"Based on the user query: '{user_query}', identify the correct numeric and categorical fields. "
        f"Use these lists to guide your choice:\n"
        f"Numeric fields: {numeric_fields}\n"
        f"Categorical fields: {categorical_fields}\n"
        f"Date fields: {date_fields}\n\n"
        f"Return a dictionary with two keys: "
        f"'numeric_field' and 'categorical_field' — each containing the exact column name "
        f"pass the dictionary to chart_generator tool to generate the chart."
            ),
            agent=data_visualizer_agent,
            expected_output=("A dictionary with keys: 'numeric_field' and 'categorical_field', "
            ),
            output_key="dict_fields"
        )


        # CREW SETUP

        crew = Crew(
            agents=[data_visualizer_agent],
            tasks=[task1],
        )

        with st.spinner("🤖 CrewAI is processing your request..."):
            result = crew.kickoff()

        # DISPLAY RESULTS
        st.subheader("🧠 CrewAI Insights")
        st.write(result.raw)


    else:
        st.info("Please enter a chart query to continue.")
else:
    st.info("Please upload a CSV file to start.")



