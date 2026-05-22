# Text-to-SQL Generator - Project Documentation

## 📐 Architecture Overview

### System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                        │
│                    (Streamlit)                          │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              Text-to-SQL Engine                          │
│  ┌─────────────────────────────────────────────┐       │
│  │  Rule-Based Parser (Current)                 │       │
│  │  - Pattern Matching                          │       │
│  │  - Keyword Detection                         │       │
│  │  - Template-based Generation                 │       │
│  └─────────────────────────────────────────────┘       │
│                       OR                                 │
│  ┌─────────────────────────────────────────────┐       │
│  │  LLM-Based Parser (Optional)                 │       │
│  │  - OpenAI GPT-4                              │       │
│  │  - Anthropic Claude                          │       │
│  │  - Context-aware Generation                  │       │
│  └─────────────────────────────────────────────┘       │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│              SQL Execution Engine                        │
│  - Query Validation                                      │
│  - Execution                                             │
│  - Result Formatting                                     │
└──────────────────────┬──────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────┐
│                  Database Layer                          │
│                  (SQLite)                               │
│  - Customers Table                                       │
│  - Products Table                                        │
│  - Orders Table                                          │
└─────────────────────────────────────────────────────────┘
```

## 🔄 Data Flow

1. **User Input**: User enters natural language question
2. **Preprocessing**: Text cleaning and normalization
3. **Schema Context**: System retrieves database schema
4. **SQL Generation**: 
   - Rule-based: Pattern matching against known patterns
   - LLM-based: API call with context to generate SQL
5. **Query Validation**: Syntax check and security validation
6. **Execution**: Query runs against database
7. **Result Processing**: Format results for display
8. **UI Update**: Display results in Streamlit interface

## 🧩 Component Details

### 1. User Interface (Streamlit)

**File**: `app.py`, `app_advanced.py`

**Responsibilities**:
- Display input forms
- Show query results
- Manage session state
- Handle user interactions
- Display analytics

**Key Features**:
- Natural language input box
- SQL code display
- Data table visualization
- Query history
- Download functionality
- Schema viewer

### 2. Text-to-SQL Engine

**Classes**: `TextToSQLGenerator`, `AdvancedTextToSQL`

**Methods**:
- `natural_language_to_sql()`: Main conversion logic
- `rule_based_sql()`: Pattern matching implementation
- `generate_sql_with_llm()`: LLM integration point

**Pattern Matching Logic**:
```python
# Count queries
if "how many" in question:
    -> SELECT COUNT(*) FROM table

# List queries  
if "show all" in question:
    -> SELECT * FROM table LIMIT 10

# Aggregation
if "total" or "sum" in question:
    -> SELECT SUM(column) FROM table

# Joins
if multiple_tables_mentioned:
    -> SELECT ... FROM table1 JOIN table2
```

### 3. Database Layer

**Technology**: SQLite3

**Schema Design**:

**Customers Table**:
- Stores customer information
- Primary key: customer_id
- Used for customer analytics

**Products Table**:
- Product catalog
- Categories and pricing
- Inventory tracking

**Orders Table**:
- Transaction records
- Links customers to purchases
- Financial data

**Relationships**:
```
customers (1) ─────── (*) orders
                          │
                         (*)
                          │
                     products (*)
```

## 🎯 Query Processing Pipeline

### Stage 1: Input Processing
```python
Input: "How many customers are there?"
↓
Normalize: "how many customers are there"
↓
Tokenize: ["how", "many", "customers", "are", "there"]
↓
Identify Intent: COUNT query
Identify Entity: customers table
```

### Stage 2: SQL Generation
```python
Pattern: "how many" + "customers"
↓
Template: SELECT COUNT(*) FROM {table}
↓
Generated SQL: "SELECT COUNT(*) as total_customers FROM customers;"
```

### Stage 3: Execution
```python
SQL Query
↓
Validate Syntax
↓
Execute Against Database
↓
Fetch Results
↓
Convert to DataFrame
```

### Stage 4: Display
```python
DataFrame
↓
Format for Display
↓
Render in Streamlit
↓
Provide Download Option
```

## 🔒 Security Considerations

### SQL Injection Prevention
- No user input directly concatenated into SQL
- Pattern-based generation only
- Parameterized queries where possible
- Query validation before execution

### Input Validation
- Whitelist of allowed patterns
- Maximum query length limits
- Restricted to SELECT operations in UI
- No DROP, DELETE, or ALTER allowed in natural language mode

## 📊 Performance Optimization

### Current Implementation
- Lightweight SQLite database
- In-memory query processing
- Session-based caching
- Lazy loading of results

### Scalability Considerations
- Connection pooling for multiple users
- Query result caching
- Pagination for large result sets
- Async query execution for complex queries

## 🧪 Testing Strategy

### Unit Tests (Recommended)
```python
def test_count_query():
    generator = TextToSQLGenerator()
    sql = generator.natural_language_to_sql("How many customers?")
    assert "COUNT(*)" in sql
    assert "customers" in sql

def test_join_query():
    generator = TextToSQLGenerator()
    sql = generator.natural_language_to_sql("Show customers with orders")
    assert "JOIN" in sql
```

### Integration Tests
- Test full pipeline from input to output
- Verify database operations
- Check UI rendering

### Sample Test Cases
| Input | Expected SQL Pattern | Expected Behavior |
|-------|---------------------|-------------------|
| "How many customers?" | SELECT COUNT(*) FROM customers | Returns single number |
| "Show all products" | SELECT * FROM products LIMIT 10 | Returns data table |
| "Total revenue" | SELECT SUM(total_amount) FROM orders | Returns single value |

## 🚀 Deployment Options

### Local Development
```bash
streamlit run app.py
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Cloud Deployment
- **Streamlit Cloud**: Direct deployment from GitHub
- **Heroku**: Use Procfile for deployment
- **AWS EC2**: Docker container deployment
- **Google Cloud Run**: Containerized deployment

## 📈 Monitoring and Logging

### Key Metrics to Track
- Query generation success rate
- Query execution time
- Error rates
- User engagement (queries per session)
- Most common query patterns

### Logging Strategy
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.info(f"Generated SQL: {sql_query}")
logger.error(f"Query failed: {error}")
logger.warning(f"Unrecognized pattern: {question}")
```

## 🔧 Configuration Management

### Environment Variables
```bash
# Database
DATABASE_PATH=sample_database.db

# LLM Integration
USE_LLM=false
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...

# Application
DEBUG_MODE=false
MAX_RESULTS=100
QUERY_TIMEOUT=30
```

## 📚 Dependencies

### Core Dependencies
- **streamlit**: UI framework
- **pandas**: Data manipulation
- **sqlite3**: Database (built-in)

### Optional Dependencies
- **openai**: GPT integration
- **anthropic**: Claude integration
- **sqlalchemy**: Advanced ORM
- **pytest**: Testing framework

## 🎓 Learning Outcomes

From this project, you'll learn:

1. **NLP Concepts**
   - Text preprocessing
   - Pattern matching
   - Intent recognition
   - Entity extraction

2. **Database Skills**
   - SQL query construction
   - Database schema design
   - Query optimization
   - JOIN operations

3. **Web Development**
   - Streamlit framework
   - Interactive UI design
   - Session state management
   - File downloads

4. **Software Engineering**
   - Code organization
   - Error handling
   - Documentation
   - Testing

## 🔄 Future Enhancements Roadmap

### Phase 1: Core Improvements
- [ ] Better pattern matching algorithms
- [ ] Support for complex WHERE clauses
- [ ] Subquery generation
- [ ] Multiple JOIN support

### Phase 2: LLM Integration
- [ ] OpenAI GPT-4 integration
- [ ] Anthropic Claude integration
- [ ] Prompt engineering optimization
- [ ] Cost optimization strategies

### Phase 3: Advanced Features
- [ ] Query optimization suggestions
- [ ] Explain query execution plans
- [ ] Visual query builder
- [ ] Natural language error messages

### Phase 4: Enterprise Features
- [ ] User authentication
- [ ] Query permissions/roles
- [ ] Audit logging
- [ ] Multi-database support

## 📖 API Documentation

### TextToSQLGenerator Class

```python
class TextToSQLGenerator:
    """Main class for converting natural language to SQL"""
    
    def __init__(self, db_path: str):
        """Initialize with database path"""
        
    def connect(self) -> bool:
        """Connect to database"""
        
    def get_schema(self) -> str:
        """Get database schema information"""
        
    def natural_language_to_sql(self, question: str, schema: str) -> str:
        """Convert natural language to SQL query"""
        
    def execute_query(self, sql_query: str) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
        """Execute SQL query and return results"""
        
    def close(self):
        """Close database connection"""
```

## 💡 Best Practices

### Query Generation
1. Always validate inputs
2. Use parameterized queries
3. Limit result set sizes
4. Handle edge cases gracefully
5. Provide meaningful error messages

### Code Quality
1. Follow PEP 8 style guide
2. Add docstrings to all functions
3. Use type hints
4. Write unit tests
5. Keep functions focused and small

### User Experience
1. Provide clear feedback
2. Show loading indicators
3. Handle errors gracefully
4. Offer example queries
5. Make results downloadable

---

**Last Updated**: February 2026
**Version**: 1.0.0
**Maintainer**: Your Name
