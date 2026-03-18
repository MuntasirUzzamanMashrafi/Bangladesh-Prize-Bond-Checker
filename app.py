import streamlit as st
import pandas as pd
from core import extract_winning_numbers_from_pdf, parse_user_input, generate_range, check_matches

st.set_page_config(page_title="Bangladesh Prize Bond Checker", layout="wide")

st.title("🇧🇩 Bangladesh Prize Bond Checker")
st.write("Upload your Prize Bond result PDFs and check if you've won a prize!")

# Initialize session state for storage
if "winning_data" not in st.session_state:
    st.session_state["winning_data"] = {}
if "uploaded_files" not in st.session_state:
    st.session_state["uploaded_files"] = []

with st.sidebar:
    st.header("1. Upload PDFs")
    uploaded_files = st.file_uploader(
        "Upload PDF files (Max 8)", 
        type="pdf", 
        accept_multiple_files=True
    )
    if uploaded_files and len(uploaded_files) > 8:
        st.warning("You have uploaded more than 8 files. Only the first 8 will be processed.")
        uploaded_files = uploaded_files[:8]

if uploaded_files:
    # Check if files have changed
    current_file_names = [f.name for f in uploaded_files]
    if st.session_state.get("uploaded_files") != current_file_names:
        with st.spinner("Extracting winning numbers from PDFs..."):
            all_winning_numbers = {}
            for pdf in uploaded_files:
                try:
                    data = extract_winning_numbers_from_pdf(pdf)
                    # Merge data from different PDFs
                    for num, cat in data.items():
                        if num not in all_winning_numbers:
                            all_winning_numbers[num] = set()
                        all_winning_numbers[num].add(cat)
                except Exception as e:
                    st.error(f"Error reading {pdf.name}: {e}")
            
            # Format the categories as comma-separated strings
            formatted_winning_numbers = {num: ", ".join(cats) for num, cats in all_winning_numbers.items()}
            
            st.session_state["winning_data"] = formatted_winning_numbers
            st.session_state["uploaded_files"] = current_file_names
            
    winning_data = st.session_state["winning_data"]
    
    st.success(f"Successfully digested {len(uploaded_files)} files!")
    st.info(f"Total unique winning numbers extracted: {len(winning_data)}")

    st.header("2. Enter Your Bond Numbers")
    
    tab1, tab2 = st.tabs(["List/Prefix Input", "Range Input"])
    
    user_numbers = []
    
    with tab1:
        manual_input = st.text_area(
            "Enter numbers separated by commas or new lines (e.g., 0017777, KA-0939930):",
            height=150
        )
        if manual_input:
            user_numbers.extend(parse_user_input(manual_input))
            
    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            start_num = st.text_input("From (e.g., 0000001):")
        with col2:
            end_num = st.text_input("To (e.g., 0001000):")
            
        if start_num and end_num:
            try:
                if len(start_num.strip()) == 7 and len(end_num.strip()) == 7 and start_num.strip().isdigit() and end_num.strip().isdigit():
                    range_numbers = generate_range(start_num.strip(), end_num.strip())
                    user_numbers.extend(range_numbers)
                    st.success(f"Generated {len(range_numbers)} numbers from the given range.")
                else:
                    st.error("Please enter exactly 7 digits for both 'From' and 'To' fields.")
            except Exception:
                st.error("Invalid range format.")
                
    user_numbers = list(set(user_numbers))
    
    st.divider()
    
    check_btn = st.button("🔍 Check Matches", type="primary", use_container_width=True)
    
    if check_btn:
        if not user_numbers:
            st.warning("Please enter some numbers to check in Step 2.", icon="⚠️")
        else:
            with st.spinner("Hunting for matches..."):
                matches = check_matches(user_numbers, winning_data)
                
                st.header("3. Results")
                if matches:
                    st.balloons()
                    st.success(f"🎉 CONGRATULATIONS! MATCH FOUND! ({len(matches)} match(es))")
                    
                    df = pd.DataFrame(matches, columns=["Number", "Prize Category"])
                    st.dataframe(df, use_container_width=True, hide_index=True)
                    
                    # CSV Export
                    csv = df.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="📥 Download Results as CSV",
                        data=csv,
                        file_name='prize_bond_matches.csv',
                        mime='text/csv',
                        use_container_width=True
                    )
                else:
                    st.error("NO MATCH FOUND. Better luck next time! 😢")
                    
                with st.expander("Show status of all your checked numbers"):
                    status_list = []
                    for num in user_numbers:
                        if num in winning_data:
                            status_list.append({"Number": num, "Status": "✅ Match", "Prize": winning_data[num]})
                        else:
                            status_list.append({"Number": num, "Status": "❌ No Match", "Prize": "-"})
                    st.dataframe(pd.DataFrame(status_list), use_container_width=True, hide_index=True)

else:
    st.info("👈 Please upload at least one PDF file in the sidebar to begin.")
