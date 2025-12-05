# 📦 PDF to Excel AI - Streamlit Package

## 📂 Nội dung Package

Package này chứa tất cả file cần thiết để deploy ứng dụng PDF to Excel AI sử dụng Streamlit.

### File Structure

```
pdf-to-excel-ai/
│
├── 📄 app.py                    # Main Streamlit application (11.5 KB)
│   └── Ứng dụng chính, chứa tất cả logic
│
├── 📋 requirements.txt          # Python dependencies
│   └── List các thư viện cần cài (4 thư viện)
│
├── 🎨 .streamlit/
│   ├── config.toml              # Cấu hình theme & server
│   └── secrets.toml.template    # Template cho API key (optional)
│
├── 🚫 .gitignore               # Git ignore patterns
│   └── Các file không nên commit
│
├── 📖 README.md                 # Documentation đầy đủ (5 KB)
│   └── Hướng dẫn chi tiết về tính năng, cài đặt, sử dụng
│
├── 🚀 DEPLOYMENT.md             # Deployment guide (5 KB)
│   └── Hướng dẫn deploy chi tiết (Streamlit Cloud, Docker, VPS)
│
├── ⚡ QUICKSTART.md             # Quick start guide (3 KB)
│   └── Hướng dẫn nhanh 5 phút để chạy app
│
└── 📊 SUMMARY.md                # Technical summary (8 KB)
    └── So sánh với bản gốc, technical details, improvements
```

## 🎯 Nên đọc file nào?

### Nếu bạn muốn...

**1. Chạy ngay lập tức (5 phút)**
👉 Đọc: `QUICKSTART.md`
```bash
pip install -r requirements.txt
streamlit run app.py
```

**2. Deploy lên Internet (10 phút)**
👉 Đọc: `DEPLOYMENT.md` → Phần "Streamlit Cloud"

**3. Hiểu cách app hoạt động**
👉 Đọc: `SUMMARY.md` + code trong `app.py`

**4. Tùy chỉnh app**
👉 Đọc: `README.md` + `.streamlit/config.toml`

**5. Troubleshooting**
👉 Đọc: `DEPLOYMENT.md` → Phần "Troubleshooting"

## 🚀 Quick Start (3 commands)

```bash
# 1. Install
pip install -r requirements.txt

# 2. Run
streamlit run app.py

# 3. Open browser → http://localhost:8501
```

## 🌐 Deploy to Streamlit Cloud (Free!)

```bash
# 1. Push to GitHub
git init
git add .
git commit -m "Initial commit"
git push origin main

# 2. Go to share.streamlit.io
# 3. Click "New app"
# 4. Select your repo
# 5. Done! ✅
```

## 📋 Requirements

### Minimum
- Python 3.8+
- pip
- Internet connection (for Gemini API)

### Recommended
- Python 3.11+
- Virtual environment
- Git

## 🔑 API Key

Bạn cần Gemini API key (miễn phí):
1. Vào https://aistudio.google.com/apikey
2. Tạo API key
3. Nhập vào app khi chạy

## ✨ Features

- ✅ PDF to Excel conversion
- ✅ AI-powered table extraction (Gemini 2.0)
- ✅ Vietnamese language support
- ✅ Clean, modern UI
- ✅ CSV export with UTF-8 BOM
- ✅ Error handling
- ✅ Mobile responsive

## 🎨 Customization

### Theme (`.streamlit/config.toml`)
```toml
[theme]
primaryColor="#10b981"    # Green
backgroundColor="#ffffff"  # White
textColor="#1f2937"       # Dark gray
```

### File Size Limit (`.streamlit/config.toml`)
```toml
[server]
maxUploadSize=50  # MB
```

## 🐛 Common Issues

### "ModuleNotFoundError"
```bash
pip install --upgrade -r requirements.txt
```

### "Invalid API key"
- Check API key at https://aistudio.google.com/apikey
- Make sure no spaces/newlines

### App won't start
```bash
streamlit run app.py --server.port 8502  # Try different port
```

## 📊 File Sizes

| File | Size | Purpose |
|------|------|---------|
| app.py | 11.5 KB | Main app |
| README.md | 5.1 KB | Full docs |
| DEPLOYMENT.md | 4.9 KB | Deploy guide |
| QUICKSTART.md | 3.2 KB | Quick start |
| SUMMARY.md | 8.4 KB | Technical |
| requirements.txt | 75 B | Dependencies |
| .streamlit/config.toml | 188 B | Config |

**Total**: ~33 KB (very lightweight!)

## 🎓 Learning Path

1. **Day 1**: Run locally với QUICKSTART.md
2. **Day 2**: Deploy lên Streamlit Cloud
3. **Day 3**: Đọc code trong app.py để hiểu logic
4. **Day 4**: Customize theme và features
5. **Day 5**: Share với users và gather feedback

## 💡 Pro Tips

### Tip 1: Cache API calls
```python
@st.cache_data(ttl=3600)  # Cache 1 hour
def extract_table_from_pdf(pdf_file, api_key):
    # ...
```

### Tip 2: Environment variables
```bash
export GEMINI_API_KEY="your_key"
streamlit run app.py
```

### Tip 3: Custom domain (Streamlit Cloud)
Settings → General → Custom subdomain

## 🆘 Need Help?

### Resources
- 📖 Streamlit docs: https://docs.streamlit.io
- 🤖 Gemini API docs: https://ai.google.dev/docs
- 💬 Streamlit forum: https://discuss.streamlit.io

### Support
- ❓ Questions: Create GitHub issue
- 🐛 Bugs: Create GitHub issue
- 💡 Feature requests: Create GitHub issue

## ⚖️ License

MIT License - Feel free to use, modify, and distribute!

## 🙏 Credits

- **Google Gemini AI**: AI-powered extraction
- **Streamlit**: Web app framework
- **Pandas**: Data processing

---

## 🎉 Ready to Start!

```bash
# Clone or extract files
cd pdf-to-excel-ai

# Install & run
pip install -r requirements.txt
streamlit run app.py

# Enjoy! 🚀
```

---

**Version**: 1.0.0
**Last Updated**: December 2024
**Tested On**: Python 3.11, Streamlit 1.31.0

**⭐ If you find this useful, please star on GitHub!**
