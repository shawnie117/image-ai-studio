# Image AI Studio

A versatile AI-powered tool for image understanding, captioning, and detailed visual analysis.

## Features
- **Smart Captioning:** Generates descriptive captions for any image.
- **Visual Q&A:** Ask specific questions about the content of an image.
- **Object Detection:** Identifies key objects and their relationships within the scene.
- **Detailed Analysis:** Provides a comprehensive breakdown of colors, mood, and composition.

## Tech Stack
- **Backend:** Python
- **AI Model:** Google Gemini 1.5 Flash (Vision)
- **UI:** Gradio
- **Image Processing:** Pillow

## Setup Instructions
1. Navigate to the project folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add your Google API Key:
   ```
   GOOGLE_API_KEY=your_api_key_here
   ```
4. Run the application:
   ```bash
   python app.py
   ```

## Deployment
Perfect for **Hugging Face Spaces**. Showcases the power of large multimodal models (LMMs) in practical computer vision tasks.
