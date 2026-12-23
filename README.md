YoutubeChatBot is an AI application where you can paste the youtube video id
It will generate the transcript of that video
You can't just simply give the transcript to the LLM model since it can be of 3000+ words
For that it would be better to break it in chunks
After breaking it in chunks convert it into Embeddings using any embedding model
Here in the code HuggingFace embedding model is used
After embedding store it in the vectore dataBase which will help in semantic search, like cosine-search etc.
Take the user input as query and search it in the vector Database it will return the closed data which you will store in a variable as context
Pass that context to the LLM model with a system prompt of giving answer related to the context rather than going outside the boundary
Simply instruct the LLM to say Sorry if user go beyond the youtube transcript,i.e, the context provided
You will pass the user input as HumanMessage to the LLM
Finally it will generate the output and you will display it....:)
