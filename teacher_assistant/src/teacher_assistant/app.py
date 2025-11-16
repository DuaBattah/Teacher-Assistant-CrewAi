import gradio as gr
from main import run_teacher_assistant, save_to_docx

def process_notes(file, text_input):
    """Handles both uploaded file and direct text input."""
    notes = ""
    if file is not None:
        notes = file.read().decode("utf-8")
    elif text_input.strip():
        notes = text_input.strip()
        notes={'notes': notes}
    else:
        return "⚠️ Please provide notes either by uploading a file or typing text."

    # Run CrewAI Teacher Assistant
    results = run_teacher_assistant(notes)

    # Save output to DOCX
    file_path = save_to_docx(results)
    return results, file_path

with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("## 🧑‍🏫 Teacher Assistant Crew (Gemini + CrewAI)")
    gr.Markdown("Upload your lesson notes or paste them below to generate a plan, quiz, and teaching tips.")

    with gr.Row():
        file_input = gr.File(label="Upload .txt file (optional)")
        text_input = gr.Textbox(lines=6, placeholder="Or paste your lesson notes here...", label="Lesson Notes")

    submit_btn = gr.Button("✨ Generate Lesson Plan and Quiz")

    output_text = gr.Textbox(label="Generated Output", lines=15)
    download_link = gr.File(label="Download DOCX Result")

    submit_btn.click(fn=process_notes, inputs=[file_input, text_input], outputs=[output_text, download_link])

demo.launch(share=True)