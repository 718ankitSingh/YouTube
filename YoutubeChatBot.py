from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from youtube_transcript_api import YouTubeTranscriptApi

from dotenv import load_dotenv
import os

load_dotenv()
llm = ChatOpenAI(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
video_id = "WIW5hN-hApQ"
api = YouTubeTranscriptApi()
transcript = api.fetch(video_id)
text = "".join(
    snippet.text for snippet in transcript
)

#print(text)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap= 30
)

chunks = splitter.split_text(text)
embedding_model = HuggingFaceEmbeddings(
    model_name= "sentence-transformers/all-MiniLM-L6-v2"
)

vectorStore = FAISS.from_texts(
    chunks,
    embedding_model
)
retriver = vectorStore.as_retriever(
    search_kwargs={"k":4}
)
print("Ask Something Related to the Video: \n")
user_input = input("> ")
document = retriver.invoke(user_input)
context = "\n\n".join(
    doc.page_content for doc in document
)
messages = [SystemMessage(
    f'''You are a youtube ChatBot you are given with some lines extracted from the transcipts
       of the youtube and you have to frame a answer related to that transcript and related
       to the question given by the user
       You have to be very clear and to the point and also have to be in boundary 
       of the transcript given as context
       If user asks something not available in the context don't go beyond the document transcript
       rather reply as "Sorry :( you question is out of context"
       Transcript: {context}
    '''
)]
messages.append(HumanMessage(user_input))

response = llm.invoke(messages)
print(response.content)

# Sys = SystemMessage("Give me concise answers and if you don't know just tell the use Sorry! :(")
# hum = HumanMessage("Who is president of Spain?")

# response = llm.invoke([Sys, hum])
# print(response.content)