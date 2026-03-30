import streamlit as st
st.set_page_config(page_title="Expense Tracker", page_icon=":moneybag:", layout="wide")
st.title("Expense Tracker App")
if "expenses" not in st.session_state:
    st.session_state.expenses = []
col1, col2  = st.columns(2)

with col1:    
     st.header("🫙Add expense")
     with st.form("expense_form"):
         Expense_title = st.text_input("Expense Title")
         Expense_amount = st.number_input("Expense Amount", min_value=0)
         category = st.selectbox("Select category",["Food", "Transport", "Entertainment", "Other"])
         add = st.form_submit_button("Add Expense")
         if add:
                st.session_state.expenses.append({"title": Expense_title, "amount": Expense_amount, "category": category})
                st.success("Expense added successfully!")
with col2:
    st.subheader("Expense Summary")
    st.write(f"Total Expenses: ${sum(expense['amount'] for expense in st.session_state.expenses):.2f}")
    st.button("show detailed Expenses")
    for expense in st.session_state.expenses:
        st.write(f"{expense['title']} - ${expense['amount']:.2f} ({expense['category']})")
        expense_index = st.session_state.expenses.index(expense)
        if st.button(f"Delete {expense['title']}", key=expense_index):
            st.session_state.expenses.pop(expense_index)
            st.success("Expense deleted successfully!")