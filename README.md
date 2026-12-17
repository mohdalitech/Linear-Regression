# Linear Regression Demonstration using Python

## 📌 About the Project

This project demonstrates the working of **Linear Regression** using Python and Streamlit.

It uses a sample dataset containing years of work experience and corresponding salaries to calculate the slope and intercept of the regression line. Based on these calculated values, the program predicts the expected salary for a user-entered number of years of experience.

The project focuses on understanding the mathematical implementation of Linear Regression rather than relying on pre-built machine learning libraries.

## 🚀 Features

- Displays a sample dataset of years of experience and salaries.
- Calculates the slope and intercept using the Least Squares Method.
- Implements the Linear Regression equation.
- Accepts user input for years of experience.
- Predicts the expected salary based on the input.
- Provides an interactive interface using Streamlit.
- Displays the prediction with a typewriter-style effect.

## 🧮 Mathematical Approach

The program uses the Linear Regression equation:

**y = a + bx**

Where:

- `y` = Predicted salary
- `x` = Years of experience
- `a` = Y-intercept
- `b` = Slope of the regression line

The slope is calculated using:
b=[n*sum(XY)-sum(X)*sum(Y)]/[n*sum(x^2)-(sum(x))^2]

The intercept is calculated using:
a=sum(Y)-b*sum(X)/n

After calculating the slope and intercept, the program applies the regression equation to predict the expected salary.

## 📂 Dataset

The program uses the following sample dataset:

| Years of Experience | Salary |
|---|---:|
| 1 | 35,000 |
| 2 | 42,000 |
| 3 | 51,000 |
| 4 | 58,000 |
| 5 | 65,000 |

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **Streamlit** – Interactive web application interface.



## 🎯 Learning Outcomes

Through this project, I explored:

- Mathematical implementation of Linear Regression.
- Calculation of slope and intercept.
- Application of the Least Squares Method.
- Working with Python lists and list comprehensions.
- Using Streamlit to build interactive applications.
- Implementing basic salary prediction using a regression equation.

## ⚠️ Note

This project uses a small, predefined sample dataset for educational and demonstration purposes. The predictions are illustrative and should not be considered actual salary estimates.

---

**Developed as part of my journey towards learning Python and Machine Learning.** 🚀
