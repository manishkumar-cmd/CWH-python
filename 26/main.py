# # key=""
# # client=OpenAI(
# #     api_key=os.environ.get("OPENAI_API_KEY")
# # )
# chat_completion=client.chat.completions.create(
#     message=[
#         {"role":"user","content":"Hello"}
#     ],
# model="gpt-4o",
# )
# def completions(message):
#     chat_completion=client.chat.completions.create(
#     message=[
#         {"role":"user","content":message}
#     ],
# model="gpt-4o",
# )
#     return chat_completion.choices[0].message.content

# print(completions("Hello"))
# if __name__=="__main__":
#     # print(completions("Hello"))
#     print(completions("Hey i m jaddu , how can i help you"))
#     while True:
#         user_question=input("You: ")
#         print(completions(user_question))
#         if user_question=="exit":
#             break