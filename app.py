import streamlit as st
import groq

# Direct API key
import os
client = groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))
# App Title
st.title("🛢️ SQL Query Generator")
st.write("Describe what you want in plain English — AI writes the SQL for you!")

st.write("---")

# Table information
st.write("### Step 1 — Tell me about your table")
table_name = st.text_input("Table name:", placeholder="e.g. customers, orders, employees")
columns = st.text_area("Column names:", placeholder="e.g. id, name, age, city, salary, department")

st.write("---")

# Question
st.write("### Step 2 — Ask your question in English")
question = st.text_input("What do you want to find?", placeholder="e.g. Find all customers from Chennai with salary above 50000")

st.write("---")

# Generate button
if st.button("⚡ Generate SQL Query"):
    if not table_name or not columns or not question:
        st.warning("Please fill all fields above!")
    else:
        with st.spinner("AI is writing your SQL query..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert SQL developer. Write clean, correct SQL queries based on user requirements. Always explain the query after writing it."
                    },
                    {
                        "role": "user",
                        "content": f"""Write a SQL query for this:

Table name: {table_name}
Columns: {columns}
Question: {question}

Give me:
1. The SQL Query
2. Simple explanation of what the query does
3. Expected output description"""
                    }
                ]
            )

        # Show result
        st.write("### ⚡ Generated SQL Query")
        st.code(response.choices[0].message.content, language="sql")

        # Copy tip
        st.info("💡 Tip: Click the copy icon on the top right of the code box to copy your query!")