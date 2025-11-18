import requests
import streamlit as st

def buscar_letra(banda, musica):
    endpoint = f"https://api.lyrics.ovh/v1/{banda}/{musica}"
    response = requests.get(endpoint)
    if response.status_code == 200:
        return response.json()["lyrics"]
    else:
        return None

st.image("https://i.imgur.com/SmktDIH.png")
st.title("Letras de Músicas")

banda = st.text_input("Digite o nome da banda ou artista: ", key="banda")
musica = st.text_input("Digite o nome da música: ", key="musica")
pesquisar = st.button("Pesquisar")

if pesquisar:
    letra = buscar_letra(banda, musica)
    if letra is not None:
        st.success("Letra encontrada!")
        st.text(letra)
    else:
        st.error("Letra não encontrada. Verifique o nome da banda/artista e/ou da música.")