# Created with GrishteSync
# https://suryasticsai.github.io/GrishteSync
# Suryasticsai | suryasticsai@gmail.com
import gradio as gr
from transformers import pipeline
import os

# Load the model
model_name = "wikipedia-question-answering"
question_answerer = pipeline('question-answering', model=model_name, tokenizer=model_name)

# Function to get biography
def get_biography(name):
    try:
        # Use the model to get the biography
        question = f"What is the biography of {name}?"
        answer = question_answerer(question, "Wikipedia")
        return answer['answer']
    except Exception as e:
        return str(e)

# Create the Gradio app
demo = gr.Interface(
    fn=get_biography,
    inputs=[gr.Textbox(label="Name")],
    outputs=[gr.Textbox(label="Biography")],
    title="Biography App",
    description="Enter a name to get their biography"
)

demo.queue()
print("Made with GrishteSync | Suryasticsai | suryasticsai@gmail.com")
demo.launch(server_name="0.0.0.0", server_port=7860)