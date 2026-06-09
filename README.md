# Create a simple chatbot using google API

simpleBot is a hybrid chatbot that follows the logic Skeleton architecture :
    • Known messages → answered instantly from a local dictionary.
    • Unkown messages → passed to Google Gemini for an intelligent response.

            User input
                ↓
  Sanitization (lowercase + strip)
                ‖
                ‖——— In dictionary ? ——YES——→ instant response.
                ‖
                ‖——— NO ——→ Gemini LLM ——→ AI-generated response.

# Requirements

    • Python 3.12.10
    • A Free Google Gemini APIs key

# 🚹 Author
    • Abdelali EL GHAZI — Engineering student, AI & Web Development
