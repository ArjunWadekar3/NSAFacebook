from llama_cpp import Llama

llm = Llama(
    model_path=r"C:\facebook-agent\Models\Phi-4-mini-instruct-Q2_K.gguf",
    n_ctx=2048,
    verbose=True
)

prompt = "Q: What is 2+2?\nA:"

response = llm.create_completion(
    prompt=prompt,
    max_tokens=20,
    temperature=0
)

print(response)