# 🚀 Quick Start Guide - Text-to-SQL Generator

## Get Started in 3 Minutes!

### Step 1: Install Dependencies (30 seconds)

Open your terminal and run:

```bash
pip install streamlit pandas
```

That's it! SQLite comes built-in with Python.

### Step 2: Run the Application (10 seconds)

**For Basic Version:**
```bash
streamlit run app.py
```

**For Advanced Version (with LLM option):**
```bash
streamlit run app_advanced.py
```

### Step 3: Start Asking Questions! (2 minutes)

The app will open in your browser. Try these questions:

1. **Simple Count:**
   - "How many customers are there?"

2. **List Data:**
   - "Show all products"

3. **Analytics:**
   - "What is the total revenue?"

4. **Complex Query:**
   - "Show customers with their orders"

## 🎯 What You Get

- ✅ **Working Application**: Fully functional text-to-SQL converter
- ✅ **Sample Database**: Pre-populated with customer, product, and order data
- ✅ **Interactive UI**: Beautiful Streamlit interface
- ✅ **Query History**: Track all your queries
- ✅ **Export Results**: Download data as CSV
- ✅ **LLM Ready**: Easy integration with OpenAI or Claude

## 📁 Project Files

| File | Description |
|------|-------------|
| `app.py` | Basic Streamlit application |
| `app_advanced.py` | Advanced version with more features |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |
| `DOCUMENTATION.md` | Technical architecture details |
| `setup.sh` | Linux/Mac setup script |
| `setup.bat` | Windows setup script |

## 🔧 Troubleshooting

### Issue: "streamlit: command not found"
**Solution:** Install streamlit: `pip install streamlit`

### Issue: Database not created
**Solution:** The database auto-creates on first run. Just run the app again.

### Issue: Port 8501 already in use
**Solution:** Use a different port: `streamlit run app.py --server.port 8502`

## 🎓 Next Steps

1. **Try All Example Questions**: Explore different query types
2. **Check the Schema**: Use the sidebar to see database structure
3. **Write Custom SQL**: Use the custom SQL tab
4. **Add LLM Integration**: Follow README.md for OpenAI/Claude setup
5. **Extend the Project**: Add your own features!

## 💡 Pro Tips

- Use the **Query History** to review past queries
- Click example questions in the sidebar for quick testing
- Enable "Show SQL" to learn how questions convert to SQL
- Download results as CSV for further analysis
- Check the Analytics tab for quick insights

## 🌟 Features to Explore

### Basic Version (`app.py`)
- Natural language to SQL conversion
- Query execution and results display
- Query history tracking
- CSV export
- Schema visualization

### Advanced Version (`app_advanced.py`)
- All basic features PLUS:
- LLM integration option (OpenAI/Claude)
- Tabbed interface (Query Builder, Custom SQL, Analytics)
- Enhanced analytics dashboard
- Quick metrics display
- More example questions

## 📚 Learn More

- **Full Documentation**: See `README.md`
- **Architecture Details**: See `DOCUMENTATION.md`
- **Streamlit Docs**: https://docs.streamlit.io
- **SQLite Tutorial**: https://www.sqlitetutorial.net

## 🎉 You're Ready!

You now have a complete, working Text-to-SQL generator. This is a great portfolio project that demonstrates:

- ✅ Natural Language Processing
- ✅ Database Operations
- ✅ Web Application Development
- ✅ User Interface Design
- ✅ Full-Stack Development Skills

**Happy Querying! 🚀**

---

Need help? Check the README.md or DOCUMENTATION.md files for detailed information.
