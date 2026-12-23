
FEATURE:- YoutubeChatBot is an AI application where you can paste the youtube video id.
STEPS IT WILL FOLLOW:-
1. It will generate the transcript of that video.
2. You can't just simply give the transcript to the LLM model since it can be of 3000+ words.
3. For that it would be better to break it in chunks.
4. After breaking it in chunks convert it into Embeddings using any embedding model.
5. Here in the code HuggingFace embedding model is used.
6. After embedding store it in the vectore dataBase which will help in semantic search, like cosine-search etc.
7. Take the user input as query and search it in the vector Database it will return the closed data which you will store in a variable as context.
8. Pass that context to the LLM model with a system prompt of giving answer related to the context rather than going outside the boundary.
9. Simply instruct the LLM to say Sorry if user go beyond the youtube transcript,i.e, the context provided.
10.You will pass the user input as HumanMessage to the LLM.
11.Finally it will generate the output and you will display it....:).
