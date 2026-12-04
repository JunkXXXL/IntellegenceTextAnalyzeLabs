from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import numpy as np

np.random.seed(42)
torch.manual_seed(42)

target=["Столбов", "Силой"]

tokenizer = AutoTokenizer.from_pretrained("ai-forever/ruGPT-3.5-13B")
model = AutoModelForCausalLM.from_pretrained("ai-forever/ruGPT-3.5-13B", device_map="cpu")

model.eval()

def generate(
    model, tok, text,
    do_sample=True, max_length=100, repetition_penalty=5.0,
    top_k=5, top_p=0.95, temperature=0.05,
    num_beams=1,
    no_repeat_ngram_size=3
    ):
    with torch.no_grad():
      input_ids = tok.encode(text, return_tensors="pt")
      print(model.generate.__globals__['__file__'])
      out = model.generate(
          input_ids,
          max_length=max_length,
          repetition_penalty=repetition_penalty,
          do_sample=do_sample,
          top_k=top_k, top_p=top_p, temperature=temperature,
          num_beams=num_beams, no_repeat_ngram_size=no_repeat_ngram_size
          )
    return list(map(tok.decode, out))

print(generate(model, tok=tokenizer, text="Энергомонтаж-строй предоставляет услугу установки электрических "))


