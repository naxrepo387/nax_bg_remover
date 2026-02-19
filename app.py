import streamlit as st
from rembg import remove
from PIL import Image
import io

# Configuração inicial da página
st.set_page_config(page_title="AI Background Remover", layout="centered")

st.title("✂️ AI Background Remover")
st.write("Upload an image to remove its background instantly.")

# Upload da imagem
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Abrir a imagem carregada
    input_image = Image.open(uploaded_file)
    
    # Mostrar a imagem original ao utilizador
    st.image(input_image, caption='Original Image', use_container_width=True)
    
    # Botão para processar
    if st.button('Remove Background'):
        with st.spinner('Processing...'):
            # Preparar a imagem para o motor de IA
            img_byte_arr = io.BytesIO()
            input_image.save(img_byte_arr, format='PNG')
            
            # Executar a remoção do fundo
            result = remove(img_byte_arr.getvalue())
            
            # Converter o resultado de volta para imagem
            output_image = Image.open(io.BytesIO(result))
            
            # Mostrar o resultado final
            st.image(output_image, caption='Background Removed', use_container_width=True)
            
            # Criar o botão de download
            st.download_button(
                label="Download Image",
                data=result,
                file_name="background_removed.png",
                mime="image/png"
            )
