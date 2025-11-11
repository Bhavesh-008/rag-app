from langchain.chains import RetrievalQA
from utils.llm_selector import load_llm

def get_answer(query, vectorstore, llm_choice, gemini_key=None, openai_key=None):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
    llm = load_llm(llm_choice, gemini_key, openai_key)

    if llm_choice == "Gemini":
        results = retriever.get_relevant_documents(query)
        context = "\n".join([r.page_content for r in results[:3]])
        response = llm.generate_content(f"Answer based on context:\n{context}\n\nQuestion: {query}")
        answer = response.text
        top_chunks = [r.page_content for r in results[:3]]
        return answer, top_chunks

    qa = RetrievalQA.from_chain_type(llm=llm, retriever=retriever)
    results = retriever.get_relevant_documents(query)
    top_chunks = [r.page_content for r in results[:3]]
    return qa.run(query), top_chunks
