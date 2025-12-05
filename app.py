import streamlit as st
import base64
import json
import pandas as pd
from io import BytesIO
import google.generativeai as genai
from typing import List, Dict, Any

# Page configuration
st.set_page_config(
    page_title="PDF to Excel AI",
    page_icon="📊",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        background: linear-gradient(90deg, #10b981 0%, #3b82f6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        text-align: center;
        color: #6b7280;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background: linear-gradient(90deg, #10b981 0%, #3b82f6 100%);
        color: white;
        font-weight: 600;
        border-radius: 0.5rem;
        padding: 0.75rem;
        border: none;
    }
    .stButton>button:hover {
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    div[data-testid="stFileUploader"] {
        border: 2px dashed #3b82f6;
        border-radius: 1rem;
        padding: 2rem;
        background-color: #eff6ff;
    }
    .success-box {
        padding: 1rem;
        background-color: #d1fae5;
        border-left: 4px solid #10b981;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        background-color: #fee2e2;
        border-left: 4px solid #ef4444;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .feature-card {
        background-color: white;
        padding: 1.5rem;
        border-radius: 1rem;
        border: 1px solid #e5e7eb;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

def configure_gemini_api(api_key: str):
    """Configure Gemini API with the provided key"""
    try:
        genai.configure(api_key=api_key)
        return True
    except Exception as e:
        st.error(f"Lỗi cấu hình API: {str(e)}")
        return False

def extract_table_from_pdf(pdf_file, api_key: str) -> List[Dict[str, Any]]:
    """Extract table data from PDF using Gemini AI"""
    try:
        # Configure API
        if not configure_gemini_api(api_key):
            return []
        
        # Read PDF as bytes and convert to base64
        pdf_bytes = pdf_file.read()
        base64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
        
        # Initialize Gemini model
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
        # Prompt in Vietnamese
        prompt = """
        Bạn là một chuyên gia xử lý dữ liệu. Nhiệm vụ của bạn là phân tích file PDF được cung cấp.
        1. Tìm các bảng dữ liệu chính hoặc danh sách có cấu trúc trong tài liệu.
        2. Trích xuất toàn bộ dữ liệu đó.
        3. Trả về kết quả dưới dạng một mảng JSON các đối tượng (JSON Array of Objects).
        4. Các khóa (keys) của đối tượng phải là tiêu đề cột của bảng. Nếu bảng không có tiêu đề, hãy tự đặt tên hợp lý (ví dụ: Cot1, Cot2).
        5. Giữ nguyên định dạng dữ liệu (số, ngày tháng, tiền tệ) và giữ nguyên Tiếng Việt.
        6. Nếu có nhiều bảng, hãy gộp chúng lại nếu cấu trúc giống nhau, hoặc chỉ lấy bảng quan trọng nhất chứa nhiều dữ liệu nhất.
        7. Chỉ trả về JSON thuần, không markdown, không ```json```.
        """
        
        # Create content parts
        pdf_part = {
            "mime_type": "application/pdf",
            "data": base64_pdf
        }
        
        # Generate content
        response = model.generate_content(
            [pdf_part, prompt],
            generation_config=genai.GenerationConfig(
                response_mime_type="application/json",
            )
        )
        
        # Parse response
        if not response.text:
            raise Exception("Không nhận được phản hồi từ Gemini.")
        
        # Clean response text (remove markdown if present)
        response_text = response.text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]
        response_text = response_text.strip()
        
        data = json.loads(response_text)
        
        # Handle different response formats
        if isinstance(data, list):
            return data
        elif isinstance(data, dict):
            # Sometimes models wrap the array in a key
            for value in data.values():
                if isinstance(value, list):
                    return value
        
        raise Exception("Cấu trúc dữ liệu trả về không hợp lệ.")
        
    except json.JSONDecodeError as e:
        st.error(f"Lỗi phân tích JSON: {str(e)}")
        st.error(f"Response text: {response.text[:500]}")
        return []
    except Exception as e:
        st.error(f"Lỗi khi xử lý PDF: {str(e)}")
        return []

def convert_to_csv(data: List[Dict[str, Any]], filename: str) -> bytes:
    """Convert extracted data to CSV with UTF-8 BOM for Excel compatibility"""
    if not data:
        return b''
    
    df = pd.DataFrame(data)
    
    # Convert to CSV with UTF-8 BOM for Excel
    csv_buffer = BytesIO()
    # Add BOM for Excel UTF-8 compatibility
    csv_buffer.write('\ufeff'.encode('utf-8'))
    df.to_csv(csv_buffer, index=False, encoding='utf-8')
    csv_buffer.seek(0)
    
    return csv_buffer.getvalue()

# Main app
def main():
    # Header
    st.markdown('<h1 class="main-header">📊 PDF to Excel AI</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Chuyển đổi PDF sang Excel trong tích tắc với AI</p>', unsafe_allow_html=True)
    
    # API Key input in sidebar
    with st.sidebar:
        st.markdown("### ⚙️ Cấu hình")
        api_key = st.text_input(
            "Gemini API Key",
            type="password",
            help="Nhập API key của bạn từ Google AI Studio"
        )
        
        if not api_key:
            st.warning("⚠️ Vui lòng nhập API key để sử dụng")
            st.markdown("""
            **Hướng dẫn lấy API key:**
            1. Truy cập [Google AI Studio](https://aistudio.google.com/apikey)
            2. Đăng nhập với tài khoản Google
            3. Tạo API key mới
            4. Copy và paste vào đây
            """)
        
        st.markdown("---")
        st.markdown("### 📋 Hướng dẫn sử dụng")
        st.markdown("""
        1. Nhập API key ở trên
        2. Tải lên file PDF
        3. Chờ AI xử lý
        4. Tải xuống file Excel
        """)
        
        st.markdown("---")
        st.markdown("### 💡 Lưu ý")
        st.markdown("""
        - File PDF phải chứa bảng dữ liệu rõ ràng
        - Hỗ trợ tiếng Việt đầy đủ
        - Dữ liệu xuất ra ở định dạng CSV (mở được bằng Excel)
        """)
    
    # Main content
    if not api_key:
        # Show features when no API key
        st.info("👆 Vui lòng nhập Gemini API Key ở thanh bên trái để bắt đầu")
        
        # Feature showcase
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            <div class="feature-card">
                <h3>🎯 Định dạng bảng thông minh</h3>
                <p>Tự động phát hiện tiêu đề cột và hàng, xử lý cả các bảng phức tạp hoặc bị góp ô.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div class="feature-card">
                <h3>🤖 Công nghệ Gemini 2.0</h3>
                <p>Sử dụng model AI mới nhất của Google để đọc hiểu tài liệu như con người.</p>
            </div>
            """, unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div class="feature-card">
                <h3>📥 Xuất Excel (CSV) chuẩn</h3>
                <p>File xuất ra hỗ trợ đầy đủ tiếng Việt (UTF-8) và tương thích mọi phiên bản Excel.</p>
            </div>
            """, unsafe_allow_html=True)
        
    else:
        # File upload
        uploaded_file = st.file_uploader(
            "📄 Tải lên file PDF của bạn",
            type=['pdf'],
            help="Chọn file PDF chứa bảng dữ liệu cần trích xuất"
        )
        
        if uploaded_file:
            # Display file info
            col1, col2 = st.columns([2, 1])
            with col1:
                st.info(f"📄 File: **{uploaded_file.name}** ({uploaded_file.size / 1024:.1f} KB)")
            with col2:
                if st.button("🔄 Tải file khác"):
                    st.rerun()
            
            # Process button
            if st.button("✨ Trích xuất dữ liệu", type="primary"):
                with st.spinner("🤖 Gemini đang đọc và trích xuất dữ liệu từ file của bạn..."):
                    # Reset file pointer
                    uploaded_file.seek(0)
                    
                    # Extract data
                    extracted_data = extract_table_from_pdf(uploaded_file, api_key)
                    
                    if extracted_data:
                        # Store in session state
                        st.session_state['extracted_data'] = extracted_data
                        st.session_state['filename'] = uploaded_file.name
                        st.success("✅ Trích xuất dữ liệu thành công!")
                    else:
                        st.error("❌ Không tìm thấy dữ liệu bảng nào trong file PDF này.")
        
        # Display results if available
        if 'extracted_data' in st.session_state and st.session_state['extracted_data']:
            data = st.session_state['extracted_data']
            filename = st.session_state.get('filename', 'document.pdf')
            
            st.markdown("---")
            
            # Results header
            col1, col2 = st.columns([2, 1])
            with col1:
                st.markdown(f"### ✅ Kết quả trích xuất")
                st.caption(f"Từ file: **{filename}** • Tổng {len(data)} dòng")
            with col2:
                # Download button
                csv_data = convert_to_csv(data, filename)
                if csv_data:
                    st.download_button(
                        label="📥 Tải Excel (.csv)",
                        data=csv_data,
                        file_name=f"{filename.replace('.pdf', '')}_extracted.csv",
                        mime="text/csv",
                        type="primary"
                    )
            
            # Display data
            df = pd.DataFrame(data)
            st.dataframe(
                df,
                use_container_width=True,
                height=400
            )
            
            # Footer info
            st.caption(f"💡 Powered by Gemini 2.0 Flash • Hiển thị tất cả {len(data)} dòng")

if __name__ == "__main__":
    main()
