import streamlit as st
import sqlite3
import pandas as pd
import os
from typing import Optional, Tuple

st.set_page_config(
    page_title="Text-to-SQL with LLM",
    page_icon="🤖",
    layout="wide"
)

if 'query_history' not in st.session_state:
    st.session_state.query_history = []

class AdvancedTextToSQL:
    def __init__(self, db_path: str = "sample_database.db", use_llm: bool = False, api_key: str = None):
        self.db_path = db_path
        self.connection = None
        self.use_llm = use_llm
        self.api_key = api_key
        
    def connect(self):
        try:
            self.connection = sqlite3.connect(self.db_path)
            return True
        except Exception as e:
            st.error(f"Database connection error: {str(e)}")
            return False
    
    def get_schema(self) -> str:
        if not self.connection:
            return "No database connected"
        
        cursor = self.connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        schema_info = ""
        for table in tables:
            table_name = table[0]
            schema_info += f"Table: {table_name}\n"
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            for col in columns:
                schema_info += f"  - {col[1]} ({col[2]})\n"
            
            # Get sample data
            cursor.execute(f"SELECT * FROM {table_name} LIMIT 2")
            samples = cursor.fetchall()
            if samples:
                schema_info += f"  Sample rows: {len(samples)}\n"
            schema_info += "\n"
        
        return schema_info
    
    def generate_sql_with_llm(self, question: str, schema: str) -> str:
        """
        Generate SQL using LLM API (placeholder for OpenAI/Claude/other LLM)
        To use this, you'd need to:
        1. Install openai or anthropic library
        2. Add API key
        3. Make API call
        """
        
        if not self.use_llm or not self.api_key:
            return self.rule_based_sql(question)
        
        # Example prompt for LLM
        prompt = f"""Given the following database schema:

{schema}

Convert this natural language question into a SQL query:
Question: {question}

Return only the SQL query, nothing else. Make sure the query is valid SQLite syntax.
"""
        
        # Here you would call the LLM API
        # Example with OpenAI (commented out):
        """
        import openai
        openai.api_key = self.api_key
        
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a SQL expert. Generate only valid SQLite queries."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )
        
        sql_query = response.choices[0].message.content.strip()
        return sql_query
        """
        
        # For now, fall back to rule-based
        st.info("LLM integration is a placeholder. Add your API key and uncomment the code to use it.")
        return self.rule_based_sql(question)
    
    def rule_based_sql(self, question: str) -> str:
        """Enhanced rule-based SQL generation"""
        q = question.lower()
        
        # Count queries
        if any(word in q for word in ["how many", "count", "number of"]):
            if "customer" in q:
                return "SELECT COUNT(*) as total_customers FROM customers;"
            elif "order" in q:
                return "SELECT COUNT(*) as total_orders FROM orders;"
            elif "product" in q:
                return "SELECT COUNT(*) as total_products FROM products;"
        
        # List/Show queries
        if any(word in q for word in ["list", "show", "all", "display"]):
            limit = "LIMIT 10"
            if "customer" in q:
                if "email" in q:
                    return f"SELECT customer_name, email FROM customers {limit};"
                return f"SELECT * FROM customers {limit};"
            elif "product" in q:
                if "price" in q:
                    return f"SELECT product_name, price FROM products ORDER BY price DESC {limit};"
                return f"SELECT * FROM products {limit};"
            elif "order" in q:
                return f"SELECT * FROM orders {limit};"
        
        # Aggregation queries
        if "total" in q or "sum" in q:
            if "revenue" in q or "sales" in q:
                return "SELECT SUM(total_amount) as total_revenue FROM orders;"
            if "order" in q and "customer" in q:
                return """SELECT c.customer_name, SUM(o.total_amount) as total_spent
                         FROM customers c
                         JOIN orders o ON c.customer_id = o.customer_id
                         GROUP BY c.customer_id, c.customer_name
                         ORDER BY total_spent DESC;"""
        
        if "average" in q or "avg" in q:
            if "price" in q:
                return "SELECT AVG(price) as average_price FROM products;"
            if "order" in q:
                return "SELECT AVG(total_amount) as average_order_value FROM orders;"
        
        # Top/Highest queries
        if any(word in q for word in ["top", "highest", "most expensive", "best"]):
            if "product" in q:
                num = 5
                for word in q.split():
                    if word.isdigit():
                        num = int(word)
                return f"SELECT * FROM products ORDER BY price DESC LIMIT {num};"
            if "customer" in q:
                return """SELECT c.customer_name, COUNT(o.order_id) as order_count, SUM(o.total_amount) as total_spent
                         FROM customers c
                         JOIN orders o ON c.customer_id = o.customer_id
                         GROUP BY c.customer_id, c.customer_name
                         ORDER BY total_spent DESC
                         LIMIT 5;"""
        
        # Category/Group queries
        if "category" in q or "group" in q:
            return """SELECT category, COUNT(*) as product_count, 
                     AVG(price) as avg_price, MIN(price) as min_price, MAX(price) as max_price
                     FROM products
                     GROUP BY category;"""
        
        # Join queries
        if ("customer" in q and "order" in q) or "join" in q:
            return """SELECT c.customer_name, c.email, c.city, 
                     o.order_id, o.order_date, o.total_amount, o.status
                     FROM customers c
                     LEFT JOIN orders o ON c.customer_id = o.customer_id
                     ORDER BY o.order_date DESC
                     LIMIT 20;"""
        
        # Status queries
        if "pending" in q or "status" in q:
            return "SELECT * FROM orders WHERE status = 'Pending';"
        
        # Date range queries
        if "recent" in q or "latest" in q:
            if "order" in q:
                return "SELECT * FROM orders ORDER BY order_date DESC LIMIT 10;"
        
        return "-- Unable to generate SQL. Try: API integration or manual SQL query"
    
    def execute_query(self, sql_query: str) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
        try:
            if not sql_query.strip() or sql_query.startswith("--"):
                return None, "No valid SQL query"
            
            df = pd.read_sql_query(sql_query, self.connection)
            return df, None
        except Exception as e:
            return None, f"Error: {str(e)}"
    
    def close(self):
        if self.connection:
            self.connection.close()

def create_sample_database():
    db_path = "sample_database.db"
    
    if os.path.exists(db_path):
        return db_path
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        customer_name TEXT NOT NULL,
        email TEXT,
        city TEXT,
        country TEXT,
        registration_date DATE
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL,
        stock_quantity INTEGER
    )
    """)
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_date DATE,
        total_amount REAL,
        status TEXT,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
    )
    """)
    
    customers = [
        (1, 'John Smith', 'john@email.com', 'New York', 'USA', '2023-01-15'),
        (2, 'Emma Wilson', 'emma@email.com', 'London', 'UK', '2023-02-20'),
        (3, 'Michael Brown', 'michael@email.com', 'Toronto', 'Canada', '2023-03-10'),
        (4, 'Sophie Davis', 'sophie@email.com', 'Sydney', 'Australia', '2023-04-05'),
        (5, 'James Miller', 'james@email.com', 'Berlin', 'Germany', '2023-05-12'),
        (6, 'Lisa Anderson', 'lisa@email.com', 'Paris', 'France', '2023-06-18'),
        (7, 'David Taylor', 'david@email.com', 'Tokyo', 'Japan', '2023-07-22'),
    ]
    cursor.executemany("INSERT INTO customers VALUES (?, ?, ?, ?, ?, ?)", customers)
    
    products = [
        (1, 'Laptop Pro', 'Electronics', 1299.99, 50),
        (2, 'Wireless Mouse', 'Electronics', 29.99, 200),
        (3, 'Office Chair', 'Furniture', 249.99, 75),
        (4, 'Desk Lamp', 'Furniture', 49.99, 150),
        (5, 'Coffee Maker', 'Appliances', 89.99, 100),
        (6, 'Bluetooth Speaker', 'Electronics', 79.99, 120),
        (7, 'Standing Desk', 'Furniture', 399.99, 40),
        (8, 'Mechanical Keyboard', 'Electronics', 149.99, 80),
        (9, 'Monitor 4K', 'Electronics', 499.99, 60),
        (10, 'Ergonomic Mouse Pad', 'Accessories', 24.99, 300),
    ]
    cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?, ?)", products)
    
    orders = [
        (1, 1, '2023-06-01', 1329.98, 'Completed'),
        (2, 2, '2023-06-05', 279.98, 'Completed'),
        (3, 1, '2023-06-10', 49.99, 'Completed'),
        (4, 3, '2023-06-15', 649.98, 'Pending'),
        (5, 4, '2023-06-20', 89.99, 'Completed'),
        (6, 2, '2023-06-25', 229.98, 'Completed'),
        (7, 5, '2023-07-01', 399.99, 'Shipped'),
        (8, 1, '2023-07-05', 579.98, 'Completed'),
        (9, 6, '2023-07-10', 1299.99, 'Completed'),
        (10, 3, '2023-07-15', 149.99, 'Pending'),
    ]
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders)
    
    conn.commit()
    conn.close()
    
    return db_path

def main():
    st.title("🤖 Advanced Text-to-SQL Generator")
    st.markdown("Natural language database queries with optional LLM integration")
    
    db_path = create_sample_database()
    
    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        use_llm = st.checkbox("Enable LLM Integration (OpenAI/Claude)", value=False)
        api_key = None
        
        if use_llm:
            st.info("To use LLM integration, you need to:")
            st.markdown("""
            1. Install: `pip install openai` or `pip install anthropic`
            2. Enter your API key below
            3. Uncomment the API code in `generate_sql_with_llm()`
            """)
            api_key = st.text_input("API Key", type="password")
        
        st.markdown("---")
        st.header("📊 Database Schema")
        
        generator = AdvancedTextToSQL(db_path, use_llm, api_key)
        if generator.connect():
            schema = generator.get_schema()
            st.text_area("Tables & Columns", schema, height=300)
        
        st.markdown("---")
        st.subheader("💡 Example Questions")
        examples = [
            "How many customers do we have?",
            "Show all products sorted by price",
            "What is the total revenue?",
            "List top 5 customers by spending",
            "Count products by category",
            "Show pending orders",
            "What's the average order value?",
            "List customers with their orders"
        ]
        for ex in examples:
            if st.button(ex, key=ex):
                st.session_state.selected_question = ex
    
    # Initialize generator
    generator = AdvancedTextToSQL(db_path, use_llm, api_key)
    if not generator.connect():
        st.error("Failed to connect to database")
        return
    
    # Main interface
    tab1, tab2, tab3 = st.tabs(["🔍 Query Builder", "✍️ Custom SQL", "📈 Analytics"])
    
    with tab1:
        question = st.text_area(
            "Enter your question:",
            value=st.session_state.get('selected_question', ''),
            placeholder="e.g., Show me the top 10 customers by total spending",
            height=100
        )
        
        col1, col2, col3 = st.columns(3)
        with col1:
            generate_btn = st.button("🚀 Generate & Execute", type="primary", use_container_width=True)
        with col2:
            show_sql = st.checkbox("Show SQL", value=True)
        with col3:
            explain = st.checkbox("Explain Query", value=False)
        
        if generate_btn and question:
            with st.spinner("Generating SQL..."):
                schema = generator.get_schema()
                
                if use_llm and api_key:
                    sql_query = generator.generate_sql_with_llm(question, schema)
                else:
                    sql_query = generator.rule_based_sql(question)
                
                st.session_state.query_history.append((question, sql_query))
                
                if show_sql:
                    st.code(sql_query, language="sql")
                
                if explain:
                    st.info(f"**Query Explanation:** This query retrieves data based on your question: '{question}'")
                
                if not sql_query.startswith("--"):
                    df, error = generator.execute_query(sql_query)
                    
                    if error:
                        st.error(error)
                    elif df is not None:
                        st.success(f"✅ Query executed successfully! Found {len(df)} rows.")
                        
                        # Display results
                        st.dataframe(df, use_container_width=True)
                        
                        # Metrics for single-value results
                        if len(df.columns) == 1 and len(df) == 1:
                            col1, col2, col3 = st.columns([1, 2, 1])
                            with col2:
                                st.metric(
                                    label=df.columns[0].replace('_', ' ').title(),
                                    value=f"{df.iloc[0, 0]:,.2f}" if isinstance(df.iloc[0, 0], float) else df.iloc[0, 0]
                                )
                        
                        # Download
                        csv = df.to_csv(index=False)
                        st.download_button(
                            "📥 Download CSV",
                            csv,
                            "query_results.csv",
                            "text/csv"
                        )
                else:
                    st.warning("⚠️ Could not generate SQL. Try rephrasing or use custom SQL.")
    
    with tab2:
        st.subheader("Execute Custom SQL Query")
        custom_sql = st.text_area(
            "Enter SQL query:",
            placeholder="SELECT * FROM customers WHERE city = 'New York';",
            height=150
        )
        
        if st.button("▶️ Execute", type="primary"):
            if custom_sql:
                df, error = generator.execute_query(custom_sql)
                
                if error:
                    st.error(error)
                elif df is not None:
                    st.dataframe(df, use_container_width=True)
                    st.download_button(
                        "📥 Download",
                        df.to_csv(index=False),
                        "results.csv",
                        "text/csv"
                    )
    
    with tab3:
        st.subheader("📊 Quick Analytics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Total customers
            df, _ = generator.execute_query("SELECT COUNT(*) as count FROM customers")
            if df is not None:
                st.metric("Total Customers", df.iloc[0, 0])
            
            # Total products
            df, _ = generator.execute_query("SELECT COUNT(*) as count FROM products")
            if df is not None:
                st.metric("Total Products", df.iloc[0, 0])
        
        with col2:
            # Total orders
            df, _ = generator.execute_query("SELECT COUNT(*) as count FROM orders")
            if df is not None:
                st.metric("Total Orders", df.iloc[0, 0])
            
            # Total revenue
            df, _ = generator.execute_query("SELECT SUM(total_amount) as revenue FROM orders")
            if df is not None:
                st.metric("Total Revenue", f"${df.iloc[0, 0]:,.2f}")
        
        st.markdown("---")
        
        # Products by category
        df, _ = generator.execute_query("""
            SELECT category, COUNT(*) as count, AVG(price) as avg_price
            FROM products
            GROUP BY category
        """)
        if df is not None:
            st.subheader("Products by Category")
            st.dataframe(df, use_container_width=True)
    
    # Query history
    if st.session_state.query_history:
        with st.expander("📜 Query History"):
            for i, (q, sql) in enumerate(reversed(st.session_state.query_history[-10:]), 1):
                st.markdown(f"**{i}. {q}**")
                st.code(sql, language="sql")
                st.markdown("---")
    
    generator.close()

if __name__ == "__main__":
    main()
