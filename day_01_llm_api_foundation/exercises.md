# Ngày 1 — Bài Tập & Phản Ánh
## Nền Tảng LLM API | Phiếu Thực Hành

**Thời lượng:** 1:30 giờ  
**Cấu trúc:** Lập trình cốt lõi (60 phút) → Bài tập mở rộng (30 phút)

---

## Phần 1 — Lập Trình Cốt Lõi (0:00–1:00)

Chạy các ví dụ trong Google Colab tại: https://colab.research.google.com/drive/172zCiXpLr1FEXMRCAbmZoqTrKiSkUERm?usp=sharing

Triển khai tất cả TODO trong `template.py`. Chạy `pytest tests/` để kiểm tra tiến độ.

**Điểm kiểm tra:** Sau khi hoàn thành 4 nhiệm vụ, chạy:
```bash
python template.py
```
Bạn sẽ thấy output so sánh phản hồi của GPT-4o và GPT-4o-mini.

---

## Phần 2 — Bài Tập Mở Rộng (1:00–1:30)

### Bài tập 2.1 — Độ Nhạy Của Temperature
Gọi `call_openai` với các giá trị temperature 0.0, 0.5, 1.0 và 1.5 sử dụng prompt **"Hãy kể cho tôi một sự thật thú vị về Việt Nam."**

**Bạn nhận thấy quy luật gì qua bốn phản hồi?** (2–3 câu)
> Với temperature thấp (0.0, 0.5), mô hình cho kết quả rất giống nhau, đều nói về Hang Sơn Đoòng với nội dung gần như trùng lặp. Khi temperature tăng lên (1.0), mô hình chọn chủ đề hoàn toàn khác (cà phê Việt Nam), cho thấy tính ngẫu nhiên và sáng tạo cao hơn. Temperature càng cao, kết quả càng đa dạng và khó dự đoán.

**Bạn sẽ đặt temperature bao nhiêu cho chatbot hỗ trợ khách hàng, và tại sao?**
> Nên đặt temperature khoảng 0.0 – 0.3 vì chatbot hỗ trợ khách hàng cần câu trả lời chính xác, nhất quán và đáng tin cậy. Temperature thấp đảm bảo cùng một câu hỏi sẽ luôn nhận được câu trả lời tương tự, tránh gây nhầm lẫn cho khách hàng.

---

### Bài tập 2.2 — Đánh Đổi Chi Phí
Xem xét kịch bản: 10.000 người dùng hoạt động mỗi ngày, mỗi người thực hiện 3 lần gọi API, mỗi lần trung bình ~350 token.

**Ước tính xem GPT-4o đắt hơn GPT-4o-mini bao nhiêu lần cho workload này:**
> Tổng token/ngày = 10.000 × 3 × 350 = 10.500.000 token. Chi phí GPT-4o = (10.500.000 / 1.000) × $0.010 = **$105/ngày**. Chi phí GPT-4o-mini = (10.500.000 / 1.000) × $0.0006 = **$6.30/ngày**. Vậy GPT-4o đắt hơn GPT-4o-mini khoảng **16.67 lần** ($105 / $6.30 ≈ 16.67). Tính theo tháng: GPT-4o ≈ $3.150/tháng so với GPT-4o-mini ≈ $189/tháng.

**Mô tả một trường hợp mà chi phí cao hơn của GPT-4o là xứng đáng, và một trường hợp GPT-4o-mini là lựa chọn tốt hơn:**
> **GPT-4o xứng đáng:** Trong hệ thống phân tích hợp đồng pháp lý hoặc y tế, nơi yêu cầu độ chính xác cao, khả năng suy luận phức tạp và hiểu ngữ cảnh sâu — sai sót có thể gây hậu quả nghiêm trọng, nên chi phí cao hơn là chấp nhận được. **GPT-4o-mini phù hợp hơn:** Với chatbot hỏi đáp FAQ đơn giản, phân loại email, hoặc tóm tắt nội dung ngắn — những tác vụ không đòi hỏi suy luận phức tạp, GPT-4o-mini cho kết quả đủ tốt với chi phí thấp hơn rất nhiều.

---

### Bài tập 2.3 — Trải Nghiệm Người Dùng với Streaming
**Streaming quan trọng nhất trong trường hợp nào, và khi nào thì non-streaming lại phù hợp hơn?** (1 đoạn văn)
> Streaming quan trọng nhất khi phản hồi dài và người dùng cần thấy kết quả ngay lập tức, ví dụ chatbot hội thoại, viết bài, hay giải thích khái niệm phức tạp. Khi dùng streaming, người dùng thấy từng từ xuất hiện thay vì đợi 3-5 giây mới nhận được toàn bộ phản hồi, tạo cảm giác tương tác mượt mà và giảm cảm giác chờ đợi. Ngược lại, non-streaming phù hợp hơn khi cần xử lý hậu kỳ toàn bộ phản hồi trước khi hiển thị, ví dụ: trích xuất dữ liệu JSON từ phản hồi, phân loại văn bản, hoặc gọi API trong pipeline tự động (backend-to-backend) nơi không có người dùng trực tiếp chờ đợi. Trong các trường hợp này, non-streaming đơn giản hơn về mặt code và dễ xử lý lỗi hơn.


## Danh Sách Kiểm Tra Nộp Bài
- [x] Tất cả tests pass: `pytest tests/ -v`
- [x] `call_openai` đã triển khai và kiểm thử
- [x] `call_openai_mini` đã triển khai và kiểm thử
- [x] `compare_models` đã triển khai và kiểm thử
- [x] `streaming_chatbot` đã triển khai và kiểm thử
- [x] `retry_with_backoff` đã triển khai và kiểm thử
- [x] `batch_compare` đã triển khai và kiểm thử
- [x] `format_comparison_table` đã triển khai và kiểm thử
- [x] `exercises.md` đã điền đầy đủ
- [ ] Sao chép bài làm vào folder `solution` và đặt tên theo quy định 
