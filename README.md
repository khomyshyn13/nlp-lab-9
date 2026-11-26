---
title: NLP-екзаменатор
emoji: 🎓
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.49.1
app_file: app.py
python_version: "3.11"
pinned: false
---

# NLP-екзаменатор

Навчальний вебзастосунок, який проводить усний іспит з NLP у форматі текстового діалогу. Llama 3.3 70B через Groq викликає локальні інструменти для уточнення відповіді або оцінювання теми. Наприкінці застосунок обчислює середній бал і показує відгук.

## Локальний запуск

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Відкрийте http://127.0.0.1:7860. Введіть ім’я `Тестовий Студент`, email `student@example.com` і власний [ключ Groq](https://console.groq.com/keys). Відомості для демовходу спільні. Для демонстрації використовуйте вигадані відповіді й дані.
