######################
# Import libraries
######################

import pandas as pd
import streamlit as st
import altair as alt
from PIL import Image

######################
# Page Title
######################

image = Image.open('dna-logo.png')
st.image(image, use_container_width=True)

st.write("""
# DNA Nucleotide Count Web App

This app counts the nucleotide composition of query DNA!

***
""")

######################
# Input Text Box
######################

st.header('DNA Sequence')

if 'sequence_input' not in st.session_state:
    st.session_state.sequence_input = ''
if 'show_results' not in st.session_state:
    st.session_state.show_results = False
if 'sequence' not in st.session_state:
    st.session_state.sequence = ''

if 'clear_count' not in st.session_state:
    st.session_state.clear_count = 0

st.markdown("#### Sequence Input")
sequence_input = st.text_area("Sequence Input", 
    placeholder="Enter DNA sequence here...", 
    height=200, 
    label_visibility="hidden",
    key=f"seq_{st.session_state.clear_count}")

col1, col2 = st.columns(2)
with col1:
    search_button = st.button("🔍 Search")
with col2:
    clear_button = st.button("🗑️ Clear")

if clear_button:
    st.session_state.clear_count += 1
    st.session_state.show_results = False
    st.session_state.sequence = ''
    st.rerun()

if search_button and sequence_input:
    sequence = sequence_input.strip().splitlines()
    if sequence[0].startswith('>'):
        sequence = sequence[1:]
    sequence = ''.join(sequence).upper().strip()
    st.session_state.sequence = sequence
    st.session_state.show_results = True

st.write("***")

if st.session_state.show_results and st.session_state.sequence:
    sequence = st.session_state.sequence

    st.header('INPUT (DNA Query)')
    st.write(sequence)

    st.header('OUTPUT (DNA Nucleotide Count)')

    ### 1. Print dictionary
    st.subheader('1. Print dictionary')
    def DNA_nucleotide_count(seq):
        d = dict([
                ('A', seq.count('A')),
                ('T', seq.count('T')),
                ('G', seq.count('G')),
                ('C', seq.count('C'))
                ])
        return d

    X = DNA_nucleotide_count(sequence)
    st.write(X)

    ### 2. Print text
    st.subheader('2. Print text')
    st.write('There are  ' + str(X['A']) + ' adenine (A)')
    st.write('There are  ' + str(X['T']) + ' thymine (T)')
    st.write('There are  ' + str(X['G']) + ' guanine (G)')
    st.write('There are  ' + str(X['C']) + ' cytosine (C)')

    ### 3. Display DataFrame
    st.subheader('3. Display DataFrame')
    df = pd.DataFrame.from_dict(X, orient='index')
    df = df.rename({0: 'count'}, axis='columns')
    df.reset_index(inplace=True)
    df = df.rename(columns={'index': 'nucleotide'})
    st.write(df)

    ### 4. Display Bar Chart using Altair
    st.subheader('4. Display Bar chart')
    p = alt.Chart(df).mark_bar().encode(
        x='nucleotide',
        y='count',
        color=alt.Color('nucleotide', scale=alt.Scale(
            domain=['A', 'T', 'G', 'C'],
            range=['#FF9F7F', '#72D5C8', '#C4A0E8', '#D4E87A']
        ), legend=None)
    )
    p = p.properties(width=alt.Step(80))
    st.write(p)

    #####>DNA Query 1
#####ATGCGATACGCTTACGCTACGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG