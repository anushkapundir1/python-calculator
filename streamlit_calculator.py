import streamlit as st

st.title("Simple Calculator")

num1= st.number_input("Enter first number:", value=0.0)
num2= st.number_input("Enter second number:", value=0.0)

operation=st.selectbox("Select operation:",
                       ("Add", "Subtract", "Multiply", "Divide", "Power", "Square Root", "Factorial", "Modulus"))

if st.button("Calculate"):
    if operation=="Add":
        result = num1 + num2
        st.write(f"{num1} + {num2} = {result}")
    elif operation=="Subtract":
        result = num1 - num2
        st.write(f"{num1} - {num2} = {result}")
    elif operation=="Multiply":
        result = num1 * num2
        st.write(f"{num1} * {num2} = {result}")
    elif operation=="Divide":
        if num2 != 0:
            result = num1 / num2
            st.write(f"{num1} / {num2} = {result}")
        else:
            st.write("Error: Division by zero")
    elif operation=="Power":
        result = num1 ** num2
        st.write(f"{num1} ^ {num2} = {result}")
    elif operation=="Square Root":
        if num1 >= 0:
            result = num1 ** 0.5
            st.write(f"Square root of {num1} = {result}")
        else:
            st.write("Error: Square root of negative number")
    elif operation=="Factorial":
        if num1 < 0 or not num1.is_integer():
            st.write("Error: Factorial of negative number or non-integer")
        else:
            n = int(num1)
            result = 1
            for i in range(2, n + 1):
                result *= i
            st.write(f"Factorial of {n} = {result}")
    elif operation=="Modulus":
        if num2 != 0:
            result = num1 % num2
            st.write(f"{num1} % {num2} = {result}")
        else:
            st.write("Error: Modulus by zero")  

    st.success("Calculation complete!")