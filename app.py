import streamlit as st
from api_calling import solution_generator,issue_generator
from PIL import Image 

st.title("Code Debugger", anchor=False)
st.subheader("Upload the image of your code error")
st.divider()


with st.sidebar:
    st.text("Controls")
    images = st.file_uploader("Upload the photo of your code",
                     type=['png','jpg','jpeg'],
                     accept_multiple_files=True)
    
    pil_images = [Image.open(img) for img in images]
    if images:
        if (len(images) > 3):
            st.error("You can upload at max 3 images")
        else:
            col = st.columns(len(images))
            for i, per_image in enumerate(images):
                with col[i]:
                    st.image(per_image)
    
    selected_option = st.selectbox("How you want to solve the problem",
                                   ("Hints", "Solutions"),index=None)
    
    pressed = st.button("Click the button to initiate AI", type="primary")

if pressed:
    if not images:
        st.error("Upload at least 1 image")
    elif not selected_option:
        st.error("Select one option")
    else:
        if selected_option == "Hints":
            with st.container(border=True):
                st.subheader("The Issues", anchor=False)
                with st.spinner("Finding Issues"):
                    issue_generate = issue_generator(pil_images)
                    st.markdown(issue_generate)
        
        elif selected_option == "Solutions":
                with st.container(border=True):
                    st.subheader("The Solution", anchor=False)
                    with st.spinner(f"Give you {selected_option}"):
                        solution_generate = solution_generator(pil_images)
                        st.markdown(solution_generate)