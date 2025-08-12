import streamlit as st
import requests
import json
from app.config.config_settings import ConfigSettings
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)


st.set_page_config(page_title="Multi AI Agent", layout="centered")
st.title("Multi AI agent using Groq and Tavily")

config = ConfigSettings()
system_prompt = st.text_area("Define your AI Agent :",height=70)
selected_model = st.selectbox("select ypur model:",config.ALLOWED_MODELS)
apply_websearch = st.checkbox("Aloow web search:")
user_query= st.text_area("Enter your query:", height =150)

API_URL= "http://127.0.0.1:9999/chat"

if st.button("Ask agent") and user_query.strip():
    payload={
        "model_name":selected_model,
        "system_prompt":system_prompt,
        "allow_search":apply_websearch,
        "messages": [user_query]
    }
    
    try:
        logger.info("Sending request to back end")
        response_from_api = requests.post(url=API_URL,json=payload)
        if response_from_api.status_code == 200:
            parsed_response = json.loads(response_from_api.content)
            agent_response= parsed_response.get("response", "")
            st.subheader("Agent response")
            st.markdown(agent_response, unsafe_allow_html=True)
        else:
             logger.error("error from API")
             st.error("error from API")
    except Exception as e:
        logger.error("Exception while calling API")
        st.error(str(CustomException("Exception while calling API")))

