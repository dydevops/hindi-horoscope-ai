
from transformers import pipeline

generator = pipeline("text-generation", model="guldasta/indic-gpt2-Hindi_Gen")

def generate_rashifal(rashi, period):
    prompt = f"{rashi} राशि का {period} राशिफल हिंदी में बताएं:"
    out = generator(prompt, max_length=120, do_sample=True, temperature=0.8, top_k=50)
    return out[0]['generated_text']


# from transformers import pipeline

# generator = None  # Global model (lazy loaded)

# def get_generator():
#     global generator
#     if generator is None:
#         generator = pipeline("text-generation", model="guldasta/indic-gpt2-Hindi_Gen")
#     return generator

# def generate_rashifal(rashi, period):
#     prompt = f"{rashi} राशि का {period} राशिफल हिंदी में बताएं:"
#     generator = get_generator()
#     result = generator(prompt, max_length=100, do_sample=True)
#     return result[0]['generated_text']

