import streamlit as st
import pandas as pd
import numpy as np


st.title("My First streamlit App")
# st.write(":streamlit: hello riya")
st.write(":100: Hello Anushka")
# st.write("Hello Riya")
st.text("Lets Start")

name=st.text_input("Enter Name: ")
if st.button("Greet"):
    st.success(f"Hello, {name}")


#Creating charts using Pandas & Numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])

st.line_chart(df)
st.bar_chart(df)

# SideBar, Image & Vedio
st.subheader("Display Image")
st.image("C:\\Users\\Admin\\Downloads\\istockphoto-517188688-612x612.jpg", caption="Nature Image")
st.video("https://www.youtube.com/watch?v=hlWiI4xVXKY&list=RDhlWiI4xVXKY&start_radio=1")


#upload csv file
upload_csv=st.file_uploader("upload a CSV File",type="csv")

if upload_csv:
    df=pd.read_csv(upload_csv)
    st.dataframe(df)

# txt & markdown formatting
st.header("This is a Header")
st.subheader("This is a subheader")

st.markdown("**Bold**,*Italic*,'Code' [Link](http://streamlit.io)")
st.code("for i in range(5): print(i)", language='python')


# Input components in streamlit
st.text_input("What's your name? ")
st.text_area("write something....")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("Choose a range",0,100)
st.selectbox("select a fruit",["Apple","Banana","Cherry"])
st.multiselect("Choose toppings",["Cheese","Tomato","Olives"])
st.radio("Pick one",["Option A","options=B"])
st.checkbox("I agree to the items.")

# Matplotlib Integration
import matplotlib.pyplot as plt
fig, ax=plt.subplots()
ax.plot([1,2,3],[1,4,9])
st.pyplot(fig)
