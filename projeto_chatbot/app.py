import streamlit as st
from openai import OpenAI

ai_model = OpenAI(api_key='Chave de api do usário')

st.write('# IAbot')

if not 'lista_mensagens' in st.session_state:
    st.session_state['lista_mensagens'] = []

texto_user = st.chat_input('Escreva aqui')

for mensagem in st.session_state['lista_mensagens']:
    role = mensagem['role']
    content = mensagem ['content']
    st.chat_message(role).write(content)

if texto_user:
    st.chat_message('user').write(texto_user)
    mensagem_user = {'role': 'user', 'content': texto_user}
    st.session_state['lista_mensagens'].append(mensagem_user)

    resposta_ia = ai_model.chat.completions.create(messages=st.session_state['lista_mensagens'], model='gpt-4o')
    texto_resposta_ai = resposta_ia.choices[0].message.content
    st.chat_message('ai').write(texto_resposta_ai)
    mensagem_ia = {'role': 'ai', 'content': texto_resposta_ai}
    st.session_state['lista_mensagens'].append(mensagem_ia)




