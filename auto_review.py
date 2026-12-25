import os
from dotenv import load_dotenv
from autogen import AssistantAgent, UserProxyAgent

# 1. 自動讀取 .env 檔案
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("錯誤：找不到 OPENAI_API_KEY，請確認 .env 檔案是否已設定！")

llm_config = {
    "config_list": [{"model": "gpt-4o-mini", "api_key": api_key}],
    "temperature": 0.2,
}

# 2. 定義角色
coder = AssistantAgent(
    name="Coder",
    system_message="你是一位實務導向的軟體工程師。請根據需求撰寫簡潔、高效的 Python 程式碼。",
    llm_config=llm_config,
)

critic = AssistantAgent(
    name="Critic",
    system_message="You are a strict technical reviewer. Please review Coder's output and point out 2 key issues regarding performance or logic.",
    llm_config=llm_config,
)

# ★ 將變數名稱從 user_proxy 改為 controller，避免與任何使用者帳號搞混
controller = UserProxyAgent(
    name="Controller",
    human_input_mode="NEVER",
    max_consecutive_auto_reply=3, # ★ 強制限制嚴格對話 3 輪
    code_execution_config={"work_dir": "workspace", "use_docker": False},
)

# 3. 定義專案任務
task = """
請實作一個輕量級的 Python 模組，用於解析網址並萃取關鍵文字。
請 Coder 先寫出第一版，然後 Critic 進行審查，Coder 進行最後優化，總共進行 3 輪互動。
討論完成後，請將產出的程式碼與檢討報告寫入專案目錄下的 `result.md` 檔案中。
"""

print("=== 開始 AutoGen 3輪自動討論 ===")
# ★ 這裡也要跟著改成 controller
controller.initiate_chat(recipient=coder, message=task)
