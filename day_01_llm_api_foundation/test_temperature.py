import sys
sys.stdout.reconfigure(encoding='utf-8')
from template import call_openai

prompt = "Hãy kể cho tôi một sự thật thú vị về Việt Nam."

with open("temperature_results.txt", "w", encoding="utf-8") as f:
    for temp in [0.0, 0.5, 1.0, 1.5]:
        f.write(f"\n{'='*60}\n")
        f.write(f"Temperature = {temp}\n")
        f.write(f"{'='*60}\n")
        response, latency = call_openai(prompt, temperature=temp)
        f.write(f"Response: {response}\n")
        f.write(f"Latency: {latency:.2f}s\n")

print("Done! Results saved to temperature_results.txt")
