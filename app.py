import sqlite3

import gradio as gr

from examiner import answer_exam, ask_topic, start_exam


def chat_messages(session):
    return [
        {"role": item["role"], "content": item["content"]}
        for item in session["history"]
        if item["role"] in {"assistant", "user"}
    ]


def begin(session, email, name, api_key):
    if session and not session["done"]:
        raise gr.Error("Завершіть поточний іспит або оновіть сторінку.")
    if not api_key.strip():
        raise gr.Error("Введіть ключ Groq.")
    try:
        session = start_exam(email, name)
        ask_topic(session)
    except ValueError as error:
        raise gr.Error(str(error)) from None
    except sqlite3.Error:
        raise gr.Error("Не вдалося записати початок іспиту.") from None
    return session, chat_messages(session), ""


def reply(session, answer, api_key):
    try:
        session = answer_exam(session, answer, api_key)
    except ValueError as error:
        raise gr.Error(str(error)) from None
    except sqlite3.Error:
        raise gr.Error("Не вдалося зберегти результат. Повторіть відповідь.") from None
    return session, chat_messages(session), ""


with gr.Blocks(title="NLP-екзаменатор") as demo:
    gr.Markdown(
        "# NLP-екзаменатор\n"
        "Дайте відповіді на 2–3 теми курсу NLP. Наприкінці ви отримаєте оцінку та відгук за кожною темою. "
        "Після завершення діалог зберігається в журналі спроб, а відповіді передаються Groq для оцінювання."
    )
    session = gr.State(time_to_live=3600)
    with gr.Row():
        name = gr.Textbox(label="Ім’я та прізвище")
        email = gr.Textbox(label="Email")
        api_key = gr.Textbox(label="Ключ Groq", type="password")
    gr.Markdown("Демо-вхід — **Тестовий Студент**, `student@example.com`.")
    begin_button = gr.Button("Розпочати іспит", variant="primary")
    chat = gr.Chatbot(type="messages", label="Діалог", render_markdown=False)
    with gr.Row():
        answer = gr.Textbox(label="Ваша відповідь", scale=4)
        send = gr.Button("Надіслати", scale=1)
    outputs = [session, chat, answer]
    channel = {"concurrency_id": "exam", "concurrency_limit": 1}
    begin_button.click(begin, [session, email, name, api_key], outputs, **channel)
    gr.on([send.click, answer.submit], reply, [session, answer, api_key], outputs, **channel)

if __name__ == "__main__":
    demo.queue(max_size=16).launch()
