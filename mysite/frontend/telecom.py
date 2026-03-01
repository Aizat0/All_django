import streamlit as st
import requests

st.title('Telecom Project')
api_url = 'http://127.0.0.1:8000/telecom/'
gender = st.selectbox('Пол', ['Male', 'Female'])
Partner = st.selectbox('соучастник', ['Yes', 'No'])
Dependents = st.selectbox('Иждивенцы', ['Yes', 'No'])
tenure = st.number_input('срок владения', min_value=1, max_value=100, step=1)
PhoneService = st.selectbox('Телефон Сервис', ['Yes', 'No'])
MultipleLines = st.selectbox('Множественные линии', ['No phone service', 'Yes', 'No'])
InternetService = st.selectbox('Интернет-сервис', ['Fiber optic', 'No', 'Yes'])
OnlineSecurity = st.selectbox('Онлайн-безопасность', ['No internet service', 'Yes', 'No'])
OnlineBackup = st.selectbox('Онлайн-резервное копирование', ['No internet service', 'Yes', 'No'])
DeviceProtection = st.selectbox('Защита устройства', ['No internet service', 'Yes', 'No'])
TechSupport = st.selectbox('техподдержка', ['No internet service', 'Yes', 'No'])
StreamingTV = st.selectbox('Потоковое телевидение', ['No internet service', 'Yes', 'No'])
StreamingMovies = st.selectbox('Потоковые фильмы', ['No internet service', 'Yes', 'No'])
Contract = st.selectbox('Договор', ['One year', 'Two year', 'Month-to-month'])
PaperlessBilling = st.selectbox('Безбумажный счет-фактура', ['Yes', 'No'])
PaymentMethod = st.selectbox('Способ оплаты', ['Credit card (automatic)', 'Electronic check', 'Mailed check', 'Bank transfer (automatic)'])
MonthlyCharges = st.number_input('Ежемесячные платежи', min_value=0.0, step=1.0)
TotalCharges = st.number_input('Общая сумма сборов', min_value=0.0, step=1.0)

telecom_date = {
    "gender": gender,
    "Partner": Partner,
    "Dependents": Dependents,
    "tenure": tenure,
    "PhoneService": PhoneService,
    "MultipleLines": MultipleLines,
    "InternetService": InternetService,
    "OnlineSecurity": OnlineSecurity,
    "OnlineBackup": OnlineBackup,
    "DeviceProtection": DeviceProtection,
    "TechSupport": TechSupport,
    "StreamingTV": StreamingTV,
    "StreamingMovies": StreamingMovies,
    "Contract": Contract,
    "PaperlessBilling": PaperlessBilling,
    "PaymentMethod": PaymentMethod,
    "MonthlyCharges":MonthlyCharges,
    "TotalCharges": TotalCharges
}

if st.button('Проверка'):
    try:
        Answer = requests.post(api_url, json=telecom_date, timeout=10)
        if Answer.status_code == 200:
            result = Answer.json()
            st.json(result)
        else:
            st.error(f'Ошибка: {Answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')