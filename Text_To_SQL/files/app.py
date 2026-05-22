import streamlit as st
import sqlite3
import pandas as pd
import re
from typing import Optional, Tuple
import os

# Configure page
st.set_page_config(
    page_title="Text-to-SQL Generator",
    page_icon="🔍",
    layout="wide"
)

# Initialize session state
if 'query_history' not in st.session_state:
    st.session_state.query_history = []

class TextToSQLGenerator:
    def __init__(self, db_path: str = "sample_database.db"):
        self.db_path = db_path
        self.connection = None
        
    def connect(self):
        """Connect to the database"""
        try:
            self.connection = sqlite3.connect(self.db_path)
            return True
        except Exception as e:
            st.error(f"Database connection error: {str(e)}")
            return False
    
    def get_schema(self) -> str:
        """Get database schema information"""
        if not self.connection:
            return "No database connected"
        
        cursor = self.connection.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        
        schema_info = "Database Schema:\n\n"
        for table in tables:
            table_name = table[0]
            schema_info += f"Table: {table_name}\n"
            cursor.execute(f"PRAGMA table_info({table_name})")
            columns = cursor.fetchall()
            for col in columns:
                schema_info += f"  - {col[1]} ({col[2]})\n"
            schema_info += "\n"
        
        return schema_info
    
    def natural_language_to_sql(self, question: str, schema: str) -> str:
        """
        Convert natural language to SQL query using rule-based approach
        In production, this would use an LLM like GPT or Claude
        """
        question_lower = question.lower()
        
        # Simple pattern matching for demonstration
        # In real implementation, you'd use an LLM API here
        
        if "how many" in question_lower or "count" in question_lower:
            if "customer" in question_lower:
                return "SELECT COUNT(*) as total_customers FROM customers;"
            elif "order" in question_lower:
                return "SELECT COUNT(*) as total_orders FROM orders;"
            elif "product" in question_lower:
                return "SELECT COUNT(*) as total_products FROM products;"
        
        elif "all" in question_lower or "list" in question_lower or "show" in question_lower:
            if "customer" in question_lower:
                return "SELECT * FROM customers LIMIT 10;"
            elif "order" in question_lower:
                return "SELECT * FROM orders LIMIT 10;"
            elif "product" in question_lower:
                return "SELECT * FROM products LIMIT 10;"
        
        elif "total" in question_lower or "sum" in question_lower:
            if "revenue" in question_lower or "sales" in question_lower:
                return "SELECT SUM(total_amount) as total_revenue FROM orders;"
        
        elif "average" in question_lower or "avg" in question_lower:
            if "price" in question_lower and "product" in question_lower:
                return "SELECT AVG(price) as average_price FROM products;"
            elif "order" in question_lower:
                return "SELECT AVG(total_amount) as average_order_value FROM orders;"
        
        elif "top" in question_lower or "highest" in question_lower or "most expensive" in question_lower:
            if "product" in question_lower:
                return "SELECT * FROM products ORDER BY price DESC LIMIT 5;"
            elif "customer" in question_lower and "order" in question_lower:
                return """SELECT c.customer_name, COUNT(o.order_id) as order_count 
                         FROM customers c 
                         JOIN orders o ON c.customer_id = o.customer_id 
                         GROUP BY c.customer_id, c.customer_name 
                         ORDER BY order_count DESC LIMIT 5;"""
        
        elif "join" in question_lower or ("customer" in question_lower and "order" in question_lower):
            return """SELECT c.customer_name, o.order_id, o.order_date, o.total_amount 
                     FROM customers c 
                     JOIN orders o ON c.customer_id = o.customer_id 
                     LIMIT 10;"""
        
        elif "by category" in question_lower:
            return """SELECT category, COUNT(*) as product_count, AVG(price) as avg_price 
                     FROM products 
                     GROUP BY category;"""
        
        # Default query if no pattern matches
        return "-- Unable to generate SQL. Please try rephrasing your question or write SQL directly."
    
    def execute_query(self, sql_query: str) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
        """Execute SQL query and return results"""
        try:
            if not sql_query.strip() or sql_query.startswith("--"):
                return None, "No valid SQL query provided"
            
            df = pd.read_sql_query(sql_query, self.connection)
            return df, None
        except Exception as e:
            return None, f"Query execution error: {str(e)}"
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()

def create_sample_database():
    """Create a sample database with dummy data"""
    db_path = "sample_database.db"
    
    if os.path.exists(db_path):
        return db_path
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create customers table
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
    
    # Create products table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        category TEXT,
        price REAL,
        stock_quantity INTEGER
    )
    """)
    
    # Create orders table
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
    
    # Insert sample data - Customers
    customers_data = [
        (1, 'John Smith', 'john@email.com', 'New York', 'USA', '2023-01-15'),
        (2, 'Emma Wilson', 'emma@email.com', 'London', 'UK', '2023-02-20'),
        (3, 'Michael Brown', 'michael@email.com', 'Toronto', 'Canada', '2023-03-10'),
        (4, 'Sophie Davis', 'sophie@email.com', 'Sydney', 'Australia', '2023-04-05'),
        (5, 'James Miller', 'james@email.com', 'Berlin', 'Germany', '2023-05-12'),
    ]
    cursor.executemany("INSERT INTO customers VALUES (?, ?, ?, ?, ?, ?)", customers_data)
    
    # Insert sample data - Products
    products_data = [
        (1, 'Laptop Pro', 'Electronics', 1299.99, 50),
        (2, 'Wireless Mouse', 'Electronics', 29.99, 200),
        (3, 'Office Chair', 'Furniture', 249.99, 75),
        (4, 'Desk Lamp', 'Furniture', 49.99, 150),
        (5, 'Coffee Maker', 'Appliances', 89.99, 100),
        (6, 'Bluetooth Speaker', 'Electronics', 79.99, 120),
        (7, 'Standing Desk', 'Furniture', 399.99, 40),
        (8, 'Mechanical Keyboard', 'Electronics', 149.99, 80),
    ]
    cursor.executemany("INSERT INTO products VALUES (?, ?, ?, ?, ?)", products_data)
    
    # Insert sample data - Orders
    orders_data = [
        (1, 1, '2023-06-01', 1329.98, 'Completed'),
        (2, 2, '2023-06-05', 279.98, 'Completed'),
        (3, 1, '2023-06-10', 49.99, 'Completed'),
        (4, 3, '2023-06-15', 649.98, 'Pending'),
        (5, 4, '2023-06-20', 89.99, 'Completed'),
        (6, 2, '2023-06-25', 229.98, 'Completed'),
        (7, 5, '2023-07-01', 399.99, 'Shipped'),
    ]
    cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", orders_data)
    
    conn.commit()
    conn.close()
    
    return db_path

def main():
    # Header
    st.title("🔍 Text-to-SQL Generator")
    st.markdown("Convert natural language questions into SQL queries and get instant results!")
    
    # Create sample database
    db_path = create_sample_database()
    
    # Initialize generator
    generator = TextToSQLGenerator(db_path)
    
    if not generator.connect():
        st.error("Failed to connect to database")
        return
    
    # Sidebar
    with st.sidebar:
        st.header("📊 Database Info")
        
        if st.button("🔄 View Schema"):
            schema = generator.get_schema()
            st.text_area("Schema", schema, height=400)
        
        st.markdown("---")
        st.subheader("Example Questions")
        st.markdown("""
        - How many customers are there?
        - Show all products
        - What is the total revenue?
        - List the top 5 most expensive products
        - Show customers with their orders
        - Count products by category
        - What is the average product price?
        """)
        
        st.markdown("---")
        st.subheader("Query History")
        if st.session_state.query_history:
            for i, (q, sql) in enumerate(reversed(st.session_state.query_history[-5:])):
                with st.expander(f"Query {len(st.session_state.query_history) - i}"):
                    st.text(f"Question: {q}")
                    st.code(sql, language="sql")
    
    # Main content
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("💬 Ask a Question")
        question = st.text_area(
            "Enter your question in plain English:",
            placeholder="e.g., How many orders were placed?",
            height=100
        )
    
    with col2:
        st.subheader("⚙️ Options")
        auto_execute = st.checkbox("Auto-execute query", value=True)
        show_sql = st.checkbox("Show generated SQL", value=True)
    
    # Generate button
    if st.button("🚀 Generate SQL", type="primary"):
        if question:
            with st.spinner("Generating SQL query..."):
                # Get schema for context
                schema = generator.get_schema()
                
                # Generate SQL
                sql_query = generator.natural_language_to_sql(question, schema)
                
                # Store in history
                st.session_state.query_history.append((question, sql_query))
                
                # Display generated SQL
                if show_sql:
                    st.subheader("📝 Generated SQL Query")
                    st.code(sql_query, language="sql")
                
                # Execute query if enabled
                if auto_execute and not sql_query.startswith("--"):
                    df, error = generator.execute_query(sql_query)
                    
                    if error:
                        st.error(error)
                    elif df is not None:
                        st.subheader("📊 Query Results")
                        st.dataframe(df, use_container_width=True)
                        
                        # Show metrics if applicable
                        if len(df.columns) == 1 and len(df) == 1:
                            metric_value = df.iloc[0, 0]
                            st.metric(label=df.columns[0], value=metric_value)
                        
                        # Download button
                        csv = df.to_csv(index=False)
                        st.download_button(
                            label="📥 Download Results as CSV",
                            data=csv,
                            file_name="query_results.csv",
                            mime="text/csv"
                        )
                elif sql_query.startswith("--"):
                    st.warning("Unable to generate SQL automatically. Please try rephrasing your question.")
        else:
            st.warning("Please enter a question first!")
    
    # Manual SQL execution
    st.markdown("---")
    st.subheader("✍️ Execute Custom SQL")
    custom_sql = st.text_area(
        "Or write your own SQL query:",
        placeholder="SELECT * FROM customers;",
        height=100
    )
    
    if st.button("▶️ Execute Custom Query"):
        if custom_sql:
            df, error = generator.execute_query(custom_sql)
            
            if error:
                st.error(error)
            elif df is not None:
                st.subheader("📊 Results")
                st.dataframe(df, use_container_width=True)
                
                csv = df.to_csv(index=False)
                st.download_button(
                    label="📥 Download Results",
                    data=csv,
                    file_name="custom_query_results.csv",
                    mime="text/csv"
                )
        else:
            st.warning("Please enter a SQL query!")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>💡 Tip: This is a demo using rule-based pattern matching. 
        In production, integrate with LLM APIs (OpenAI, Claude, etc.) for better accuracy.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Close connection
    generator.close()

if __name__ == "__main__":
    main()
