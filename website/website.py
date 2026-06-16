import streamlit as st



def data_inputs():
        
    st.number_input('Number of Votes', 0, None, None, 1, key='num_votes')

    st.text_input('Slido link', key='url')

    st.text_input('Question id', key='question_id')

def validate_inputs():
    if (
        st.session_state['num_votes'] == None or
        st.session_state['url'] == None or
        st.session_state['question_id'] == None
        ):
        return False
    return True



st.title('Slido Upvote')

data_inputs()

st.button('Run', key='button_pressed')

if (st.session_state['button_pressed']):
    if (validate_inputs()):        
        st.error('All fields are required')
    else:
        'hi'
