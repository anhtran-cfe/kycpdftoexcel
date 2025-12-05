# 📊 PDF to Excel AI - Streamlit App

Ứng dụng chuyển đổi PDF sang Excel sử dụng Google Gemini AI. Trích xuất tự động dữ liệu bảng từ file PDF và xuất ra định dạng CSV/Excel.

## ✨ Tính năng

- 🎯 **Định dạng bảng thông minh**: Tự động phát hiện tiêu đề cột và hàng
- 🤖 **Công nghệ Gemini 2.0**: Sử dụng AI của Google để đọc hiểu tài liệu
- 📥 **Xuất Excel chuẩn**: Hỗ trợ đầy đủ tiếng Việt (UTF-8)
- 🚀 **Xử lý nhanh**: Trích xuất dữ liệu trong vài giây
- 🌐 **Giao diện thân thiện**: Dễ sử dụng, không cần kỹ thuật

## 🚀 Hướng dẫn chạy local

### 1. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 2. Lấy Gemini API Key

1. Truy cập [Google AI Studio](https://aistudio.google.com/apikey)
2. Đăng nhập với tài khoản Google
3. Tạo API key mới
4. Lưu lại API key

### 3. Chạy ứng dụng

```bash
streamlit run app.py
```

Ứng dụng sẽ mở tại: `http://localhost:8501`

## 🌐 Deploy lên Streamlit Cloud

### Bước 1: Chuẩn bị repository

1. Tạo repository mới trên GitHub
2. Push code lên:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

### Bước 2: Deploy trên Streamlit Cloud

1. Truy cập [share.streamlit.io](https://share.streamlit.io)
2. Đăng nhập với GitHub
3. Click "New app"
4. Chọn repository, branch (main), và file (app.py)
5. Click "Deploy"

### Bước 3: Sử dụng

1. Mở ứng dụng đã deploy
2. Nhập Gemini API Key vào sidebar
3. Tải lên file PDF
4. Click "Trích xuất dữ liệu"
5. Tải xuống file Excel

## 📦 Cấu trúc thư mục

```
.
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .streamlit/
│   └── config.toml       # Streamlit configuration
├── .gitignore            # Git ignore file
└── README.md             # Documentation
```

## 🔧 Cấu hình

### File `.streamlit/config.toml`

Tùy chỉnh theme và cấu hình server:

```toml
[theme]
primaryColor="#10b981"
backgroundColor="#ffffff"
secondaryBackgroundColor="#f8fafc"
textColor="#1f2937"
font="sans serif"

[server]
maxUploadSize=50
enableXsrfProtection=true
```

### File `requirements.txt`

Các thư viện cần thiết:
- `streamlit`: Framework web app
- `google-generativeai`: Gemini AI SDK
- `pandas`: Xử lý dữ liệu
- `openpyxl`: Hỗ trợ Excel

## 🎯 Cách sử dụng

### 1. Nhập API Key
- Mở sidebar (nếu đang đóng, click mũi tên ở góc trên bên trái)
- Paste Gemini API Key vào ô input
- API key sẽ được bảo mật (type=password)

### 2. Tải lên PDF
- Click vào khu vực "Tải lên file PDF"
- Chọn file PDF từ máy tính (tối đa 50MB)
- File phải chứa bảng dữ liệu rõ ràng

### 3. Trích xuất dữ liệu
- Click nút "Trích xuất dữ liệu"
- Chờ AI xử lý (thường 5-15 giây)
- Dữ liệu sẽ hiển thị dưới dạng bảng

### 4. Tải xuất Excel
- Click nút "Tải Excel (.csv)"
- File sẽ được tải xuống với encoding UTF-8 (có BOM)
- Mở file bằng Excel, Google Sheets, hoặc bất kỳ phần mềm nào

## 🐛 Xử lý lỗi thường gặp

### Lỗi: "Invalid API key"
**Giải pháp**: Kiểm tra lại API key từ Google AI Studio

### Lỗi: "Không tìm thấy dữ liệu bảng"
**Giải pháp**: 
- Đảm bảo PDF có bảng dữ liệu rõ ràng
- Thử với PDF khác có cấu trúc đơn giản hơn

### Lỗi: "File quá lớn"
**Giải pháp**: 
- Giảm kích thước PDF (tối đa 50MB)
- Nén PDF trước khi upload

### Tiếng Việt bị lỗi trong Excel
**Giải pháp**:
- File CSV đã có UTF-8 BOM
- Nếu vẫn lỗi, mở Excel > Data > From Text/CSV > chọn UTF-8

## 📝 Ví dụ loại PDF phù hợp

✅ **Phù hợp:**
- Báo cáo tài chính có bảng số liệu
- Hóa đơn, bảng kê
- Danh sách nhân sự, sinh viên
- Bảng giá, catalog
- Dữ liệu khảo sát, thống kê

❌ **Không phù hợp:**
- PDF toàn văn bản, không có bảng
- PDF scan chất lượng thấp
- PDF bị mã hóa, bảo mật
- Ảnh chụp màn hình lưu dạng PDF

## 🤝 Đóng góp

Mọi đóng góp đều được hoan nghênh! Vui lòng:

1. Fork repository
2. Tạo branch mới (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Mở Pull Request

## 📄 License

Project này sử dụng MIT License - xem file LICENSE để biết thêm chi tiết.

## 🙏 Credits

- **Google Gemini AI**: Công nghệ AI trích xuất dữ liệu
- **Streamlit**: Framework tạo web app Python
- **Pandas**: Thư viện xử lý dữ liệu

## 📧 Liên hệ

Nếu có vấn đề hoặc câu hỏi, vui lòng tạo issue trên GitHub repository.

---

Made with ❤️ using Streamlit and Google Gemini AI
