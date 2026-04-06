import sys
sys.stdout.reconfigure(encoding='utf-8')

# Bài tập 2.2 — Đánh Đổi Chi Phí
# Kịch bản: 10.000 users/ngày, 3 calls/user, ~350 tokens/call

COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

users_per_day = 10_000
calls_per_user = 3
tokens_per_call = 350

total_tokens_per_day = users_per_day * calls_per_user * tokens_per_call

cost_gpt4o = (total_tokens_per_day / 1000) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
cost_mini = (total_tokens_per_day / 1000) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o-mini"]
ratio = cost_gpt4o / cost_mini

with open("exercise_2_2_results.txt", "w", encoding="utf-8") as f:
    f.write("=" * 60 + "\n")
    f.write("Bài tập 2.2 — Đánh Đổi Chi Phí\n")
    f.write("=" * 60 + "\n\n")
    f.write(f"Số users/ngày:       {users_per_day:,}\n")
    f.write(f"Số calls/user:       {calls_per_user}\n")
    f.write(f"Tokens/call:         {tokens_per_call}\n")
    f.write(f"Tổng tokens/ngày:    {total_tokens_per_day:,}\n\n")
    f.write(f"Chi phí GPT-4o:      ${cost_gpt4o:.2f}/ngày  (${cost_gpt4o * 30:.2f}/tháng)\n")
    f.write(f"Chi phí GPT-4o-mini: ${cost_mini:.2f}/ngày  (${cost_mini * 30:.2f}/tháng)\n\n")
    f.write(f"GPT-4o đắt hơn GPT-4o-mini: {ratio:.2f} lần\n")

print("Done! Kết quả lưu tại exercise_2_2_results.txt")
