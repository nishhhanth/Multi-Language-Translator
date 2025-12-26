import gradio as gr
import json
from transformers import pipeline


# model_path="../Models/models--facebook--nllb-200-distilled-600M/snapshots/f8d333a098d19b4fd9a8b18f94170487ad3f821d"
# text_translator  = pipeline("translation", model=model_path)
text_translator  = pipeline("translation", model="facebook/nllb-200-distilled-600M")


with open("language.json", "r") as f:
    data = json.load(f)

def get_code_from_language(language):
    for item in data:
        if item["language"].lower() == language.lower():
            return item["code"]
    return None


def translate_text(text,des_lang):
    # text = "Hello, How are you?"
    lang_code=get_code_from_language(des_lang)
    translation = text_translator(text, src_lang="eng_Latn", tgt_lang=lang_code)
    return translation[0]["translation_text"]

gr.close_all()
demo=gr.Interface(fn=translate_text,
                  inputs=[gr.Textbox(label="Input text to translate", lines=1), gr.Dropdown(["German","French","Hindi","Kannada"],label="Select language to translate")],
                  outputs=[gr.Textbox(label="Translated text", lines=4)],
                  title="Multilanguage translator")
demo.launch()



