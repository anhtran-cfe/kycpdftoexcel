# 🚀 QUICK START GUIDE - PDF to Excel AI

## 📦 Bước 1: Tải về và giải nén

Tất cả file đã được chuẩn bị sẵn trong thư mục outputs. Bạn cần các file sau:

```
pdf-to-excel-ai/
├── app.py                    # Main application
├── requirements.txt          # Dependencies
├── .streamlit/
│   ├── config.toml          # Streamlit config
│   └── secrets.toml.template # Secrets template
├── .gitignore               # Git ignore
├── README.md                # Full documentation
└── DEPLOYMENT.md            # Deployment guide
```

## ⚡ Bước 2: Chạy Local (Test nhanh)

### Option A: Python trực tiếp

```bash
# 1. Cài đặt
pip install -r requirements.txt

# 2. Chạy
streamlit run app.py
```

### Option B: Python venv (Khuyến nghị)

```bash
# 1. Tạo virtual environment
python -m venv venv

# 2. Activate
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Cài đặt
pip install -r requirements.txt

# 4. Chạy
streamlit run app.py
```

Mở trình duyệt: `http://localhost:8501`

## 🌐 Bước 3: Deploy lên Streamlit Cloud

### 3.1. Chuẩn bị GitHub

```bash
# Khởi tạo git
git init
git add .
git commit -m "Initial commit"

# Tạo repo trên GitHub, sau đó:
git remote add origin https://github.com/<username>/<repo-name>.git
git branch -M main
git push -u origin main
```

### 3.2. Deploy

1. Vào [share.streamlit.io](https://share.streamlit.io)
2. Đăng nhập với GitHub
3. Click "New app"
4. Chọn repository, branch (main), file (app.py)
5. Click "Deploy!"

**Xong! Đợi 2-5 phút là app sẽ live 🎉**

## 🔑 Bước 4: Lấy Gemini API Key

1. Vào [Google AI Studio](https://aistudio.google.com/apikey)
2. Đăng nhập với Google account
3. Click "Create API Key"
4. Copy API key

## 🎯 Bước 5: Sử dụng

1. Mở app (local hoặc deployed)
2. Nhập API key vào sidebar
3. Upload file PDF
4. Click "Trích xuất dữ liệu"
5. Tải xuống Excel

## ❓ Troubleshooting

### App không chạy?

```bash
# Kiểm tra Python version (cần >= 3.8)
python --version

# Cài lại dependencies
pip install --upgrade -r requirements.txt
```

### Lỗi import module?

```bash
# Clear cache và cài lại
pip cache purge
pip install -r requirements.txt
```

### PDF không trích xuất được?

- Đảm bảo PDF có bảng dữ liệu rõ ràng
- Thử với PDF đơn giản hơn
- Kiểm tra API key còn quota không

## 📚 Đọc thêm

- **README.md**: Tài liệu đầy đủ
- **DEPLOYMENT.md**: Hướng dẫn deploy chi tiết

## 💡 Tips

### Tối ưu performance

```python
# Thêm caching vào app.py
@st.cache_data
def extract_table_from_pdf(pdf_file, api_key):
    # ...
```

### Custom domain (Streamlit Cloud)

Settings > General > Custom subdomain

### Analytics

Streamlit Cloud Dashboard > Analytics

## 🆘 Cần help?

- Tạo issue trên GitHub
- Hỏi trên [Streamlit Forum](https://discuss.streamlit.io)
- Check [Gemini API docs](https://ai.google.dev/docs)

---

**Happy coding! 🚀**

Thời gian setup: ~10 phút
Độ khó: ⭐⭐☆☆☆ (2/5)
