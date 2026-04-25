from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-small")
model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-small")

def generate_answer(question, chunks, forecast_summary):
        context = " ".join(chunks)
        template = """You are a supply chain assistant. Based on the policy and forecast below, give a detailed reorder recommendation.
Policy: {context}
Forecast trend: {forecast_summary}
Question: {question}
Provide a detailed answer:"""
        prompt = template.format(context=context, forecast_summary=forecast_summary, question=question)
        inputs = tokenizer(prompt, return_tensors="pt")
        outputs=model.generate(**inputs) #unpack the dictionary as arguments is highlighted by **
        return tokenizer.decode(outputs[0], skip_special_tokens=True)

