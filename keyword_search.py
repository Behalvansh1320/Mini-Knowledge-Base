from pprint import pprint
class Collection:
    def __init__(self, title, body, text, tags):
        self.title = title
        self.body = body
        self.text = text
        self.tags = tags
        
    def chunking(self, chunk_size):
        chunks = []
        for i in range(0 , len(self.text) , chunk_size):
            chunks.append(self.text[i:i + chunk_size])
        return chunks
        
    def notes(self , t):
        if t == self.title:
         return f"The title is {self.title}, body is {self.body}, text is {self.text}, and tags are {self.tags}"
       
        
class append:
    
    def __init__(self):
        self.dic = {}
        
    def appending(self, collection):
        self.dic[collection.title]=collection
        return self.dic
        
    def title_lookup(self , title_check):
        return self.dic.get(title_check)
    #    if title_check in self.dic:
    #        return self.dic[title_check]

           
    def keyword_lookup(self , keyword_check, chunk_size):
        matches = []
        for  key , value in self.dic.items():
            for word in value.chunking(chunk_size):
                if keyword_check in word:
                    matches.append((key, word))
        return matches
       

ob1 = Collection("LLM" , "Anthropic" ,"""Large Language Models (LLMs) are artificial intelligence systems trained on massive amounts of text data to understand and generate human-like language. They use deep learning architectures, particularly transformers, to identify patterns, understand context, answer questions, summarize documents, and generate content. Models such as Claude, GPT, and Gemini can perform various tasks, including text generation, translation, coding assistance, and reasoning. LLMs process user input through tokens and generate responses based on learned statistical patterns. They are widely used in chatbots, virtual assistants, content creation, research, and software development. However, they can sometimes produce inaccurate information, which makes validation and reliable data sources important.""" , "haiku")  

ob3 = Collection("RAG" , "Anthropic" ,"""Retrieval-Augmented Generation (RAG) is a technique that combines information retrieval with Large Language Models to generate more accurate and contextually relevant answers. Instead of depending entirely on the knowledge learned during model training, a RAG system retrieves relevant information from an external knowledge source before generating a response. The process typically involves splitting documents into smaller chunks, converting those chunks into vector embeddings, and storing them in a vector database. When a user submits a query, the system converts the query into an embedding and searches for semantically similar chunks. The retrieved information is then added to the prompt and provided to the LLM as context. This approach helps reduce hallucinations and allows applications to answer questions using private, updated, or domain-specific information.""",
 "openAI")

ob2 = append()
ob2.appending(ob1)
ob2.appending(ob3)
rag = ob2.title_lookup("LLM")


# if rag:
#     result = rag.text

#     if "process typically involves splitting" in result.lower():
#         # print(rag.notes("RAG"))
#         pprint(rag.text)
#     else:
#         print("Keyword not found.")
# elseš
#     print("Title not found.")

result = ob2.keyword_lookup("reduce", 30)
if result:
       pprint(result)
else:
       print("Keyword not found.")
