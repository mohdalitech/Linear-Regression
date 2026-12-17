import streamlit as st
import time 

st.subheader("Linear Regression")
st.divider()

datas=[(1,35000),(2,42000),(3,51000),(4,58000),(5,65000)]
if "submit" not in st.session_state:
    st.session_state.submit=False
yr_of_expr=[]
salary=[]
for data in datas:
    yr_of_expr.append(data[0])
    salary.append(data[1])
#no of elements in datas
no_of_ele=len(salary)

st.table(
    {
        "Years of Experience":yr_of_expr,
        "Salary":salary,
    },
    width="content"
)
#first variable(x) square:
yr_of_expr_sq=[x*x for x in yr_of_expr]

#second variable(y) square:
salary_sq=[y*y for y in salary]

#product of (x) and (y):
yr_expr_salary=[x*y for x,y in zip(yr_of_expr,salary)]

#finding slope(b) and intercept(a)
slope=(no_of_ele*sum(yr_expr_salary)-sum(yr_of_expr)*sum(salary))/(no_of_ele*sum(yr_of_expr_sq)-(sum(yr_of_expr))**2)
intercept=(sum(salary)-slope*sum(yr_of_expr))/no_of_ele

expr=st.number_input("Enter experience in years :")
if st.button("Submit",type="primary"):
    st.session_state.submit=True
if st.session_state.submit:
    #linear regression equation:
    expect_sal=intercept+slope*expr
    st.write_stream(
        time.sleep(0.1) or char for char in f"Expected salary for {expr} years of experience is {expect_sal}."
    )