# 🔍 Text-to-SQL Generator

A complete NLP end-to-end project that converts natural language questions into SQL queries and executes them against a database.

## 🌟 Features

- **Natural Language Processing**: Convert plain English questions to SQL queries
- **Interactive UI**: Built with Streamlit for easy interaction
- **Sample Database**: Pre-populated SQLite database with customers, products, and orders
- **Query History**: Track all your queries in the session
- **Results Export**: Download query results as CSV
- **Custom SQL**: Execute your own SQL queries
- **Analytics Dashboard**: Quick insights into your data
- **LLM Integration Ready**: Placeholder for OpenAI/Claude API integration

## 📋 Prerequisites

- Python 3.8 or higher
- pip package manager

## 🚀 Installation

1. **Clone or download the project files**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

If you get an error about sqlite3, it's usually pre-installed with Python.

## 🎯 Usage

### Basic Version

Run the basic application:
```bash
streamlit run app.py
```

### Advanced Version (with LLM integration option)

Run the advanced application:
```bash
streamlit run app_advanced.py
```

The application will open in your default web browser at `http://localhost:8501`

## 💡 Example Questions

Try asking these questions:

- "How many customers are there?"
- "Show all products"
- "What is the total revenue?"
- "List the top 5 most expensive products"
- "Show customers with their orders"
- "Count products by category"
- "What is the average product price?"
- "Show pending orders"
- "List top customers by spending"

## 📊 Database Schema

The sample database includes three tables:

### Customers Table
- customer_id (Primary Key)
- customer_name
- email
- city
- country
- registration_date

### Products Table
- product_id (Primary Key)
- product_name
- category
- price
- stock_quantity

### Orders Table
- order_id (Primary Key)
- customer_id (Foreign Key)
- order_date
- total_amount
- status

## 🔧 Tech Stack

### Frontend
- **Streamlit**: Web UI framework
- **Pandas**: Data manipulation and display

### Backend
- **Python**: Core programming language
- **SQLite3**: Database engine

### NLP/ML (Extensible)
- Rule-based pattern matching (current implementation)
- Ready for LLM integration (OpenAI GPT, Anthropic Claude, etc.)

## 🎨 Project Structure

```
text-to-sql-generator/
├── app.py                  # Basic Streamlit application
├── app_advanced.py         # Advanced version with more features
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── sample_database.db     # SQLite database (auto-created)
```

## 🚀 Extending the Project

### Adding LLM Integration

To integrate with OpenAI GPT or Anthropic Claude:

1. Install the appropriate SDK:
```bash
# For OpenAI
pip install openai

# For Anthropic Claude
pip install anthropic
```

2. Add your API key in the sidebar when running `app_advanced.py`

3. Uncomment the API integration code in the `generate_sql_with_llm()` method

### Example OpenAI Integration:

```python
import openai

def generate_sql_with_llm(self, question: str, schema: str) -> str:
    openai.api_key = self.api_key
    
    prompt = f"""Given this database schema:
{schema}

Convert this question to SQL:
{question}

Return only the SQL query."""

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a SQL expert."},
            {"role": "user", "content": prompt}
        ]
    )
    
    return response.choices[0].message.content.strip()
```

### Example Anthropic Claude Integration:

```python
import anthropic

def generate_sql_with_llm(self, question: str, schema: str) -> str:
    client = anthropic.Anthropic(api_key=self.api_key)
    
    prompt = f"""Given this database schema:
{schema}

Convert this question to SQL:
{question}

Return only the SQL query."""

    message = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=1000,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return message.content[0].text.strip()
```

## 📈 Future Enhancements

- [ ] Support for multiple databases (PostgreSQL, MySQL)
- [ ] Query optimization suggestions
- [ ] Visual query builder
- [ ] Data visualization charts
- [ ] User authentication
- [ ] Query templates library
- [ ] Export to multiple formats (Excel, JSON)
- [ ] Natural language error explanations
- [ ] Advanced analytics and insights
- [ ] Multi-language support

## 🐛 Troubleshooting

### Database not found
The database is automatically created when you first run the app. If it's missing, just run the app again.

### Import errors
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt --upgrade
```

### Port already in use
If port 8501 is busy, specify a different port:
```bash
streamlit run app.py --server.port 8502
```

## 📝 Notes

- The current implementation uses rule-based pattern matching for SQL generation
- For production use, integrate with an LLM API for better accuracy
- The sample database is reset each time unless it already exists
- Query history is session-based and will be lost when you close the app

## 🤝 Contributing

Feel free to fork this project and add your own enhancements!

## 📄 License

This project is open source and available for educational purposes.

## 🎓 Learning Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [SQLite Tutorial](https://www.sqlitetutorial.net)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Anthropic Claude Documentation](https://docs.anthropic.com)

## 📧 Support

For questions or issues, please create an issue in the repository or contact the maintainer.

---

**Happy Querying! 🚀**
