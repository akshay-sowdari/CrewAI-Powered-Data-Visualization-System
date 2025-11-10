# 📊 CrewAI-Powered-Data-Visualization-Assistant

An AI-driven **data visualization assistant** that uses **CrewAI** and **Streamlit** to generate charts from CSV files — simply by describing what you want to see in natural language.

---

## 🚀 Overview

This project enables users to:
- Upload any CSV dataset
- Ask questions like  
  > “Generate a pie chart based on pizza_category and total_price”
- Automatically identify the right numeric and categorical fields
- Generate visual insights using **Matplotlib**

It’s a multi-agent AI application where **CrewAI** coordinates the tasks of understanding the query, identifying relevant fields, and rendering the requested chart.

Currently, it supports **pie charts**, with future updates planned for **bar**, **line**, and **time-series** charts.

---

## 🧠 Architecture

| Component | Type | Role |
|------------|------|------|
| **Data Visualizer Agent** | CrewAI Agent | Understands user’s chart request, maps it to available CSV columns, and invokes the appropriate visualization tool |
| **Chart Generator Tool** | CrewAI Tool | Generates and saves charts using Matplotlib |
| **Streamlit UI** | Front-End | Provides an interface to upload CSV files and input chart requests |

---

## ⚙️ Tech Stack

- **Python 3.10+**
- **CrewAI** – for AI agent orchestration
- **Streamlit** – for the interactive UI
- **Matplotlib** – for chart creation
- **Pandas** – for CSV handling and aggregation

---

## 🧩 How It Works

1. **CSV Upload:**  
   The user uploads a CSV file to the Streamlit interface.

2. **Field Detection:**  
   The system automatically detects:
   - Numeric fields (e.g., price, sales)
   - Categorical fields (e.g., category, region)
   - Date fields (if available)

3. **Natural Language Query:**  
   The user enters a command such as:  
   > “Generate a pie chart based on pizza_category and total_price”

4. **CrewAI Processing:**  
   The **Data Visualizer Agent** identifies the correct fields, forms a dictionary, and calls the `chart_generator` tool.

5. **Chart Generation:**  
   The tool generates a Matplotlib chart (currently a pie chart) and displays it directly within Streamlit.

---


