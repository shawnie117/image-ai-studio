import gradio as gr
import google.generativeai as genai
import os
from PIL import Image
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def analyze_image(image, prompt_type, custom_question):
    if image is None:
        return "Please upload an image."

    model = genai.GenerativeModel('gemini-1.5-flash')
    
    prompts = {
        "Captioning": "Generate a concise and engaging caption for this image.",
        "Detailed Analysis": "Provide a detailed analysis of this image, including objects, colors, lighting, and overall mood.",
        "Object Detection": "List all the main objects you see in this image and describe their locations.",
        "Custom Question": custom_question
    }
    
    prompt = prompts.get(prompt_type)
    if prompt_type == "Custom Question" and not custom_question:
        return "Please enter a custom question."
        
    response = model.generate_content([prompt, image])
    return response.text

# Custom CSS for a clean "Studio" look
custom_css = """
footer {visibility: hidden}
.gradio-container {
    background-color: #ffffff;
}
#header h1 {
    color: #1a202c;
    text-align: center;
}
"""

with gr.Blocks(css=custom_css, theme=gr.themes.Default(primary_hue="blue")) as demo:
    with gr.Column(elem_id="header"):
        gr.Markdown("# 🎨 Image AI Studio")
        gr.Markdown("Unlock deep insights from your images with Gemini Vision.")
    
    with gr.Row():
        with gr.Column():
            img_input = gr.Image(label="Upload Image", type="pil")
            prompt_radio = gr.Radio(["Captioning", "Detailed Analysis", "Object Detection", "Custom Question"], label="Select Task", value="Captioning")
            custom_q = gr.Textbox(label="Custom Question", placeholder="e.g., What color is the car?", visible=False)
            submit_btn = gr.Button("Analyze Image", variant="primary")
        
        with gr.Column():
            output_display = gr.Markdown(label="AI Insights")

    # Show/hide custom question textbox based on radio selection
    def toggle_custom_q(choice):
        if choice == "Custom Question":
            return gr.update(visible=True)
        return gr.update(visible=False)

    prompt_radio.change(fn=toggle_custom_q, inputs=prompt_radio, outputs=custom_q)
    submit_btn.click(fn=analyze_image, inputs=[img_input, prompt_radio, custom_q], outputs=output_display)

if __name__ == "__main__":
    demo.launch()
