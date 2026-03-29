import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client=OpenAI()

st.title ("chatbot account")
prompt=st.chat_input("hello world")
if prompt:
    with st.chat_message("user"):
         st.write(prompt)
         
    with st.chat_message("assistant"):
         response = client.responses.create(
         model="gpt-4.1",
         input=[
         {
           "role": "user",
           "content": prompt
       
      
       },
   ]
  
      )
         st.write(response.output[0].content[0].text)