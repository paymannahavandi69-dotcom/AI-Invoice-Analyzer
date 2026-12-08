import streamlit as st
import requests
import time

st.set_page_config(page_title="AI Invoice System", page_icon="🧾", layout="wide")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Invoice Analysis", "Approve Prices"])

API_BASE_URL = "http://127.0.0.1:8000"

if page == "Invoice Analysis":
    st.title("🧾 AI Invoice Analysis")
    st.caption("Upload an invoice image and ask a question about it.")

    if "history" not in st.session_state:
        st.session_state.history = []

    with st.form("crew_form"):
        uploaded_file = st.file_uploader("Upload Invoice Image", type=["jpg", "jpeg", "png"])
        question = st.text_input("Question", placeholder="e.g., What is the total?")
        submitted = st.form_submit_button("Submit")

    if submitted and uploaded_file and question:
        with st.spinner("Uploading image..."):
            try:
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                upload_res = requests.post(f"{API_BASE_URL}/upload", files=files, timeout=30)
                upload_res.raise_for_status()
                image_url = upload_res.json()["image_url"]

                with st.spinner("Analyzing invoice (this might take a while)..."):
                    run_res = requests.post(
                        f"{API_BASE_URL}/run",
                        json={"image_url": image_url, "question": question},
                        timeout=30
                    )
                    run_res.raise_for_status()
                    task_id = run_res.json()["task_id"]

                    st.info(f"Task started. ID: {task_id}. Polling for results...")

                    max_retries = 60
                    result_data = None

                    for i in range(max_retries):
                        status_res = requests.get(f"{API_BASE_URL}/status/{task_id}", timeout=10)
                        status_res.raise_for_status()
                        data = status_res.json()

                        if data["status"] == "SUCCESS":
                            result_data = data["result"]
                            st.session_state.history.append({"question": question, "result": result_data})
                            st.success("Analysis Complete!")
                            break
                        elif data["status"] == "FAILURE":
                            st.error(f"Task Failed: {data.get('error', 'Unknown error')}")
                            break
                        
                        time.sleep(2)
                    
                    if not result_data and data["status"] != "FAILURE":
                        st.error("Timeout waiting for task to complete.")

            except Exception as e:
                st.error(f"Error: {e}")

    if st.session_state.history:
        st.divider()
        st.subheader("History")
        for item in reversed(st.session_state.history):
            with st.expander(f"Q: {item['question']}"):
                st.write(item["result"])

elif page == "Approve Prices":
    st.title("💰 Approve Extracted Prices")
    st.caption("Review prices extracted by AI before saving them to the database.")

    try:
        res = requests.get(f"{API_BASE_URL}/pending-prices", timeout=10)
        res.raise_for_status()
        prices = res.json()["prices"]

        if not prices:
            st.info("No pending prices to approve.")
        else:
            for row in prices:
                price_id, item_name, price_value = row
                with st.container():
                    col1, col2, col3 = st.columns([3, 1, 1])
                    col1.write(f"**{item_name}**")
                    col2.write(f"Price: {price_value}")
                    
                    if col3.button("Approve", key=f"approve_{price_id}"):
                        approve_res = requests.post(f"{API_BASE_URL}/approve-price/{price_id}", timeout=10)
                        approve_res.raise_for_status()
                        st.success(f"Approved {item_name}")
                        st.rerun()
    except Exception as e:
        st.error(f"Error fetching pending prices: {e}")
