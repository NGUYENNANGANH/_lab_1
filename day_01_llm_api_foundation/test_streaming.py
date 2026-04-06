import sys
import time
sys.stdout.reconfigure(encoding='utf-8')

import os
import openai

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
prompt = "Giải thích ngắn gọn blockchain là gì và ứng dụng của nó."

results = []

# --- Non-streaming ---
print("Đang chạy non-streaming...")
start = time.time()
response = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=256,
)
end = time.time()
non_stream_text = response.choices[0].message.content
non_stream_latency = end - start
results.append(("Non-streaming", non_stream_latency, non_stream_text))

# --- Streaming ---
print("Đang chạy streaming...")
start = time.time()
stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": prompt}],
    max_tokens=256,
    stream=True,
)

first_token_time = None
full_response = ""
for chunk in stream:
    delta = chunk.choices[0].delta.content or ""
    if delta and first_token_time is None:
        first_token_time = time.time()
    full_response += delta
end = time.time()
stream_total_latency = end - start
stream_first_token = first_token_time - start if first_token_time else 0
results.append(("Streaming", stream_total_latency, full_response))

with open("exercise_2_3_results.txt", "w", encoding="utf-8") as f:
    f.write("=" * 60 + "\n")
    f.write("Bài tập 2.3 — Streaming vs Non-streaming\n")
    f.write("=" * 60 + "\n\n")
    f.write(f"Prompt: {prompt}\n\n")
    f.write("-" * 60 + "\n")
    f.write(f"NON-STREAMING:\n")
    f.write(f"  Thời gian chờ (user phải đợi toàn bộ): {non_stream_latency:.2f}s\n")
    f.write(f"  Response: {non_stream_text[:200]}...\n\n")
    f.write("-" * 60 + "\n")
    f.write(f"STREAMING:\n")
    f.write(f"  Thời gian đến token đầu tiên:          {stream_first_token:.2f}s\n")
    f.write(f"  Tổng thời gian stream:                  {stream_total_latency:.2f}s\n")
    f.write(f"  Response: {full_response[:200]}...\n\n")
    f.write("-" * 60 + "\n")
    f.write(f"SO SÁNH:\n")
    f.write(f"  Non-streaming: user đợi {non_stream_latency:.2f}s mới thấy bất kỳ text nào\n")
    f.write(f"  Streaming: user thấy text sau {stream_first_token:.2f}s (nhanh hơn {non_stream_latency - stream_first_token:.2f}s)\n")

print("Done! Kết quả lưu tại exercise_2_3_results.txt")
