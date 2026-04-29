from transformers import AutoProcessor, AutoModelForImageTextToText
import torch

# MODEL_PATH = "zai-org/GLM-OCR"
# messages = [
#     {
#         "role": "user",
#         "content": [
#             {
#                 "type": "image",
#                 "url": "E:/apply_team/OCEAN FX/OCEAN-FX-XR1-ES/OFX01407-1-앞장.jpg" #"E:/apply_team/OCEAN FX/OCEAN-FX-VIS-NIR-ES/OFX02326-앞장 (2022_08_13 00_53_19 UTC).jpg"
#             },
#             {
#                 "type": "text",
#                 "text": "Text Recognition:"
#             }
#         ],
#     }
# ]
# processor = AutoProcessor.from_pretrained(MODEL_PATH)
# model = AutoModelForImageTextToText.from_pretrained(
#     pretrained_model_name_or_path=MODEL_PATH,
#     torch_dtype="auto",
#     device_map="auto",
# )
# inputs = processor.apply_chat_template(
#     messages,
#     tokenize=True,
#     add_generation_prompt=True,
#     return_dict=True,
#     return_tensors="pt"
# ).to(model.device)
# inputs.pop("token_type_ids", None)
# generated_ids = model.generate(**inputs, max_new_tokens=8192)
# output_text = processor.decode(generated_ids[0][inputs["input_ids"].shape[1]:], skip_special_tokens=False)
# print(output_text)

def extract_text_img(image_url):
    MODEL_PATH = "zai-org/GLM-OCR"
    messages = [
        {
            "role": "user",
            "content": [
                {
                    "type": "image",
                    "url": image_url
                },
                {
                    "type": "text",
                    "text": "Text Recognition:"
                }
            ],
        }
    ]
    processor = AutoProcessor.from_pretrained(MODEL_PATH)
    model = AutoModelForImageTextToText.from_pretrained(
        pretrained_model_name_or_path=MODEL_PATH,
        torch_dtype="auto",
        device_map="auto",
    )
    inputs = processor.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        return_dict=True,
        return_tensors="pt"
    ).to(model.device)
    inputs.pop("token_type_ids", None)
    generated_ids = model.generate(**inputs, max_new_tokens=8192)
    output_text = processor.decode(generated_ids[0][inputs["input_ids"].shape[1]:], skip_special_tokens=False)
    return output_text



