# 🚀 Hướng dẫn Deploy chi tiết

## Phương pháp 1: Streamlit Cloud (Khuyến nghị)

### Bước 1: Chuẩn bị GitHub Repository

1. **Tạo repository mới trên GitHub**
   - Đăng nhập vào [GitHub](https://github.com)
   - Click "New repository"
   - Đặt tên repository (ví dụ: `pdf-to-excel-ai`)
   - Chọn "Public" hoặc "Private"
   - Click "Create repository"

2. **Push code lên GitHub**

```bash
# Khởi tạo git (nếu chưa có)
git init

# Thêm tất cả file
git add .

# Commit
git commit -m "Initial commit - PDF to Excel AI"

# Thêm remote origin
git remote add origin https://github.com/<username>/pdf-to-excel-ai.git

# Push lên GitHub
git branch -M main
git push -u origin main
```

### Bước 2: Deploy trên Streamlit Cloud

1. **Truy cập Streamlit Cloud**
   - Mở [share.streamlit.io](https://share.streamlit.io)
   - Đăng nhập bằng GitHub account

2. **Tạo app mới**
   - Click "New app"
   - Chọn repository vừa tạo
   - Branch: `main`
   - Main file path: `app.py`
   - App URL: Tùy chọn đặt tên (hoặc để mặc định)

3. **Deploy**
   - Click "Deploy!"
   - Chờ 2-5 phút để deploy hoàn tất

### Bước 3: Sử dụng

1. Ứng dụng sẽ tự động mở
2. Nhập Gemini API Key vào sidebar
3. Bắt đầu sử dụng!

---

## Phương pháp 2: Deploy local (Test)

### Chạy trên máy local

```bash
# Cài đặt dependencies
pip install -r requirements.txt

# Chạy app
streamlit run app.py
```

Ứng dụng sẽ mở tại: `http://localhost:8501`

---

## Phương pháp 3: Docker (Advanced)

### Tạo Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Build và run

```bash
# Build image
docker build -t pdf-to-excel-ai .

# Run container
docker run -p 8501:8501 pdf-to-excel-ai
```

---

## 🔧 Troubleshooting

### Issue 1: "ModuleNotFoundError"

**Lỗi:** `ModuleNotFoundError: No module named 'google.generativeai'`

**Giải pháp:**
```bash
pip install --upgrade -r requirements.txt
```

### Issue 2: "Invalid API key"

**Lỗi:** API key không hợp lệ

**Giải pháp:**
1. Kiểm tra API key tại [Google AI Studio](https://aistudio.google.com/apikey)
2. Đảm bảo copy toàn bộ API key (không có khoảng trắng thừa)
3. Thử tạo API key mới

### Issue 3: App không load trên Streamlit Cloud

**Giải pháp:**
1. Kiểm tra logs trong Streamlit Cloud dashboard
2. Đảm bảo `requirements.txt` có đúng dependencies
3. Kiểm tra `app.py` syntax
4. Redeploy: Settings > Reboot app

### Issue 4: PDF upload bị lỗi

**Giải pháp:**
1. Kiểm tra kích thước file (tối đa 50MB)
2. Thử với PDF đơn giản hơn
3. Đảm bảo PDF không bị mã hóa/bảo mật

### Issue 5: Gemini API quota exceeded

**Lỗi:** "429 Resource has been exhausted"

**Giải pháp:**
1. Đợi vài phút (free tier có rate limit)
2. Nâng cấp lên paid plan nếu cần
3. Tạo API key mới

---

## 🎯 Best Practices

### 1. Bảo mật API Key

❌ **Không nên:**
```python
# Hard-code API key trong code
api_key = "AIzaSyXXXXXXXXXXX"
```

✅ **Nên:**
```python
# Nhập từ user hoặc environment variable
api_key = st.text_input("API Key", type="password")
# Hoặc
api_key = os.getenv("GEMINI_API_KEY")
```

### 2. Xử lý lỗi gracefully

```python
try:
    # Process PDF
    data = extract_table_from_pdf(pdf_file, api_key)
except Exception as e:
    st.error(f"Lỗi: {str(e)}")
    st.info("Vui lòng thử lại hoặc chọn file PDF khác")
```

### 3. Cache để tối ưu performance

```python
@st.cache_data
def extract_table_from_pdf(pdf_file, api_key):
    # ... extraction logic
    pass
```

### 4. Giới hạn file size

```python
if uploaded_file.size > 50 * 1024 * 1024:  # 50MB
    st.error("File quá lớn! Tối đa 50MB")
    return
```

---

## 📊 Monitoring & Analytics

### Streamlit Cloud Analytics

1. Vào Streamlit Cloud dashboard
2. Chọn app
3. Xem "Analytics" tab
4. Theo dõi:
   - Number of users
   - Page views
   - Error rates
   - Resource usage

---

## 🔄 Updates & Maintenance

### Cập nhật app

```bash
# Pull latest changes
git pull origin main

# Make changes
# ...

# Commit and push
git add .
git commit -m "Update: <description>"
git push origin main
```

Streamlit Cloud sẽ tự động redeploy khi có commit mới!

---

## 📞 Support

Nếu gặp vấn đề không giải quyết được:

1. Kiểm tra [Streamlit docs](https://docs.streamlit.io)
2. Tạo issue trên GitHub repository
3. Hỏi trên [Streamlit Community Forum](https://discuss.streamlit.io)

---

**Good luck with your deployment! 🚀**
