import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. 讀取環境變數
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("錯誤：找不到 OPENAI_API_KEY，請確認 .env 檔案是否已設定！")

# 2. 初始化 OpenAI 用戶端
client = OpenAI(api_key=api_key)

def ask_gpt(role_system, prompt):
    """輔助函式：呼叫 GPT 進行對話"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": role_system},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )
    return response.choices[0].message.content

# 3. 定義 3 輪自動討論流程
print("=== 開始進行 3 輪自動對話辯論 ===")

# 任務需求
task = "請實作一個輕量級的 Python 模組，用於解析網址並萃取關鍵文字。"

# 第 1 輪：Coder 提出初版
print("\n【第 1 輪：Coder 提出初版程式碼】")
coder_system = "你是一位實務導向的軟體工程師。請根據需求撰寫簡潔、高效的 Python 程式碼。"
round1_code = ask_gpt(coder_system, task)
print(round1_code)

# 第 2 輪：Critic 進行嚴格審查與挑錯
print("\n【第 2 輪：Critic 進行技術審查與挑錯】")
critic_system = "你是一位嚴格的技術審查員。請針對 Coder 的產出挑出效能、邊界條件或邏輯上的 2 個關鍵問題。"
round2_critique = ask_gpt(critic_system, f"請審查以下程式碼並給出批評與改進建議：\n{round1_code}")
print(round2_critique)

# 第 3 輪：Coder 進行最終優化
print("\n【第 3 輪：Coder 根據意見進行最終優化】")
round3_final = ask_gpt(coder_system, f"請根據以下審查意見進行優化，產出最終版本的程式碼與說明：\n{round2_critique}")
print(round3_final)

# 4. 將最終成果寫入 result.md
os.makedirs("workspace", exist_ok=True)
result_path = "workspace/result.md"
with open(result_path, "w", encoding="utf-8") as f:
    f.write(f"# 3 輪自動討論結果報告\n\n## 最終產出\n{round3_final}\n\n## 審查紀錄\n{round2_critique}")

print(f"\n=== 討論結束，已成功寫入 {result_path} ===")
