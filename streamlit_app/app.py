import streamlit as st
import pandas as pd
import psycopg2

st.title("Postgres Health Check with Excel Queries")

# Sidebar for connection
st.sidebar.header("Postgres Connection")
host = st.sidebar.text_input("Host", "localhost")
port = st.sidebar.number_input("Port", 5432)
database = st.sidebar.text_input("Database", "admin")
user = st.sidebar.text_input("User", "admin")
password = st.sidebar.text_input("Password", value="admin", type="password")

# Read Excel
try:
    df = pd.read_excel('../poet_sql.xlsx')
    df = df.sort_values('id')
    st.write("Queries loaded from Excel:")
    st.dataframe(df[['id', 'name', 'purpose', 'query']])
except Exception as e:
    st.error(f"Error reading Excel: {e}")
    st.stop()

# Connect button
if st.sidebar.button("Connect"):
    try:
        conn = psycopg2.connect(
            host=host,
            port=port,
            database=database,
            user=user,
            password=password
        )
        st.sidebar.success("Connected to Postgres")
        st.session_state.conn = conn
    except Exception as e:
        st.sidebar.error(f"Connection failed: {e}")

# If connected, show queries
if 'conn' in st.session_state:
    conn = st.session_state.conn
    query_names = df['name'].tolist()
    selected_query = st.selectbox("Select Query to Run", query_names)
    if st.button("Run Query"):
        query_index = query_names.index(selected_query)
        st.write(f"Purpose: {df.iloc[query_index]['purpose']}")
        query = df.iloc[query_index]['query']
        try:
            with conn.cursor() as cur:
                cur.execute(query)
                if cur.description:  # SELECT
                    results = cur.fetchall()
                    columns = [desc[0] for desc in cur.description]
                    result_df = pd.DataFrame(results, columns=columns)
                    st.write("Results:")
                    st.dataframe(result_df)
                else:
                    st.write(f"Query executed. Rows affected: {cur.rowcount}")
            conn.commit()
        except Exception as e:
            st.error(f"Error running query: {e}")
            conn.rollback()
        st.write("---")
    
    if st.button("Run All Queries"):
        progress = st.progress(0)
        for i, (_, row) in enumerate(df.iterrows()):
            st.write(f"Running: {row['name']}")
            st.write(f"Purpose: {row['purpose']}")
            query = row['query']
            try:
                with conn.cursor() as cur:
                    cur.execute(query)
                    if cur.description:  # SELECT
                        results = cur.fetchall()
                        columns = [desc[0] for desc in cur.description]
                        result_df = pd.DataFrame(results, columns=columns)
                        st.write("Results:")
                        st.dataframe(result_df)
                    else:
                        st.write(f"Query executed. Rows affected: {cur.rowcount}")
                conn.commit()
            except Exception as e:
                st.error(f"Error running query {row['name']}: {e}")
                conn.rollback()
            st.write("---")
            progress.progress((i + 1) / len(df))