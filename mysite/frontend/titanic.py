import streamlit as st
import requests

st.title('Titanic Project')
api_url = 'http://127.0.0.1:8000/titanic/'
Pclass = st.number_input('Класс', min_value=1, max_value=3, step=1)
Sex = st.selectbox('Пол', ['female', 'male'])
Age = st.number_input('Возраст', min_value=0.0, max_value=100.0, step=1.0)
SibSp = st.number_input('Родственники', min_value=0, max_value=1, step=1)
Parch = st.number_input('Родители', min_value=0, max_value=5, step=1)
Fare = st.number_input('Цена билета', min_value=0.0, step=1.0)
Embarked = st.selectbox('Группы', ['Q', 'S', 'C'])

titanic_data = {
    "Pclass": Pclass,
    "Sex": Sex,
    "Age": Age,
    "SibSp": SibSp,
    "Parch": Parch,
    "Fare": Fare,
    "Embarked": Embarked
}

if st.button('Проверка'):
    try:
        answer = requests.post(api_url, json=titanic_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.json(result)
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')