from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets, generics, status, views
from .models import Student, House, Telecom, Titanic, Diabetes, Avocado, Mushrooms, Bank
from .serializer import StudentSerializer, HouseSerializer, TelecomSerializer, TitanicSerializer, DiabetesSerializer, AvocadoSerializer, MushroomsSerializer, BankSerializer
import joblib
import os
from django.conf import settings


model_path = os.path.join(settings.BASE_DIR, 'model.pkl')
model = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler.pkl')
scaler = joblib.load(scaler_path)

gender = ['male']
race_ethnicity = ['B', 'C', 'D', 'E']
parental_education = ["bachelor's degree", 'high school', "master's degree", 'some college', 'some high school']
lunch = ['standard']
test_preparation = ['none']

class PredictScore(views.APIView):

    def post(self, request):
        instance = StudentSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_student = data.get('Student')
            gender1_0 = [1 if new_student == name else 0 for name in gender]
            race_ethnicity1_0 = [1 if new_student == i else 0 for i in race_ethnicity]
            parental_education1_0 = [1 if new_student == i else 0 for i in parental_education]
            lunch1_0 = [1 if new_student == i else 0 for i in lunch]
            test_preparation1_0 = [1 if new_student == i else 0 for i in test_preparation]
            features = [data['math_score'],
                        data['reading_score'],
                        ] + gender1_0 + race_ethnicity1_0 + parental_education1_0 + lunch1_0 + test_preparation1_0
            scaled_data = scaler.transform([features])
            pred = model.predict(scaled_data)[0]
            new_pred = round(pred, 2)
            return Response({'PredictTelecom': new_pred,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)

model_path = os.path.join(settings.BASE_DIR, 'model (1).pkl')
model1 = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (1).pkl')
scaler1 = joblib.load(scaler_path)

Neighborhoods = [
    'Blueste', 'BrDale', 'BrkSide', 'ClearCr', 'CollgCr', 'Crawfor', 'Edwards',
    'Gilbert', 'IDOTRR', 'MeadowV', 'Mitchel', 'NAmes', 'NPkVill', 'NWAmes',
    'NoRidge', 'NridgHt', 'OldTown', 'SWISU', 'Sawyer', 'SawyerW', 'Somerst',
    'StoneBr', 'Timber', 'Veenker'
]

class PredictPrice(views.APIView):
    def post(self, request):
        instance = HouseSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_neighborhood = data.get('Neighborhood')
            neighborhood1_0 = [1 if new_neighborhood == name else 0 for name in Neighborhoods]

            features = [data['GrLivArea'],
                        data['YearBuilt'],
                        data['GarageCars'],
                        data['TotalBsmtSF'],
                        data['FullBath'],
                        data['OverallQual'],
                        ] + neighborhood1_0
            scaled_data = scaler1.transform([features])
            pred = model1.predict(scaled_data)[0]
            estimated_price = round(pred, 2)
            return Response({'PredictTelecom': estimated_price,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)

model_path = os.path.join(settings.BASE_DIR, 'model (2).pkl')
model2 = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (2).pkl')
scaler2 = joblib.load(scaler_path)

Embarked = ['Q', 'S']
Sex = ['female']

class PredictTitanic(views.APIView):
    def post(self, request):
        instance = TitanicSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_titanic = data.get('Titanic')
            Embarked1_0 = [1 if new_titanic == i else 0 for i in Embarked]
            Sex1_0 = [1 if new_titanic == i else 0 for i in Sex]
            features = [data['Pclass'],
                        data['Age'],
                        data['SibSp'],
                        data['Parch'],
                        data['Fare'],
                        ] + Embarked1_0 + Sex1_0
            scaled_data = scaler2.transform([features])
            pred = model2.predict(scaled_data)[0]
            new_pred = ['Not Survived' if pred == 0 else 'Survived']
            return Response({'PredictTelecom': new_pred,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)

model_path = os.path.join(settings.BASE_DIR, 'model (3).pkl')
model3 = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (3).pkl')
scaler3 = joblib.load(scaler_path)

person_gender = ['male']
person_education = ['Bachelor', 'Doctorate', 'High School', 'Master']
person_home_ownership = ['OTHER', 'OWN', 'RENT']
loan_intent = ['EDUCATION', 'HOMEIMPROVEMENT', 'MEDICAL', 'PERSONAL', 'VENTURE']
previous_loan_defaults_on_file = ['Yes']

class PredictBank(views.APIView):
    def post(self, request):
        instance = BankSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_bank = data.get('Bank')
            person_gender1_0 = [1 if new_bank == i else 0 for i in person_gender]
            person_education1_0 = [1 if new_bank == i else 0 for i in person_education]
            person_home_ownership1_0 = [1 if new_bank == i else 0 for i in person_home_ownership]
            loan_intent1_0 = [1 if new_bank == i else 0 for i in loan_intent]
            previous_loan_defaults_on_file1_0 = [1 if new_bank == i else 0 for i in previous_loan_defaults_on_file]
            features = [data['person_age'],
                        data['person_income'],
                        data['person_emp_exp'],
                        data['loan_amnt'],
                        data['loan_int_rate'],
                        data['loan_percent_income'],
                        data['cb_person_cred_hist_length'],
                        data['credit_score'],
                        ] + person_gender1_0 + person_education1_0 + person_home_ownership1_0 + loan_intent1_0 + previous_loan_defaults_on_file1_0
            scaled_data = scaler3.transform([features])
            pred = model3.predict(scaled_data)[0]
            new_pred = ['Rejected' if pred == 0 else 'Approved']
            return Response({'PredictTelecom': new_pred,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)

model_path = os.path.join(settings.BASE_DIR, 'model (4).pkl')
model4 = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (4).pkl')
scaler4 = joblib.load(scaler_path)

color_category = ['black', 'dark green', 'green', 'purple']

class PredictAvocado(views.APIView):
    def post(self, request):
        instance = AvocadoSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_avocado = data.get('Avocado')
            color_category1_0 = [1 if new_avocado == i else 0 for i in color_category]
            features = [data['firmness'],
                        data['hue'],
                        data['saturation'],
                        data['brightness'],
                        data['sound_db'],
                        data['weight_g'],
                        data['size_cm3'],
                        ] + color_category1_0
            scaled_data = scaler4.transform([features])
            pred = model4.predict(scaled_data)[0]
            new_pred = ['unripe' if pred == 0 else 'ripe']
            return Response({'PredictTelecom': new_pred,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)

model_path = os.path.join(settings.BASE_DIR, 'model (5).pkl')
model5 = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (5).pkl')
scaler5 = joblib.load(scaler_path)

class PredictDiabetes(views.APIView):
    def post(self, request):
        instance = DiabetesSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            features = [data['Pregnancies'],
                        data['Glucose'],
                        data['BloodPressure'],
                        data['SkinThickness'],
                        data['Insulin'],
                        data['BMI'],
                        data['DiabetesPedigreeFunction'],
                        data['Age'],
                        ]
            scaled_data = scaler5.transform([features])
            pred = model5.predict(scaled_data)[0]
            new_pred = ['No' if pred == 0 else 'Yes']
            return Response({'PredictTelecom': new_pred,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)

model_path = os.path.join(settings.BASE_DIR, 'model (6).pkl')
model6 = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (6).pkl')
scaler6 = joblib.load(scaler_path)

cap_shape = ['c', 'f', 'k', 's', 'x']
cap_surface = ['g', 's', 'y']
cap_color = ['c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']
bruises = ['t']
odor = ['c', 'f', 'l', 'm', 'n', 'p', 's', 'y']
gill_attachment = ['f']
gill_spacing = ['w']
gill_size = ['n']
gill_color = ['e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y']
stalk_shape = ['t']
stalk_root = ['b', 'c', 'e', 'r']
stalk_surface_above_ring = ['k', 's', 'y']
stalk_surface_below_ring = ['k', 's', 'y']
stalk_color_above_ring = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
stalk_color_below_ring = ['c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
veil_color = ['o', 'w', 'y']
ring_number = ['o', 't']
ring_type = ['f', 'l', 'n', 'p']
spore_print_color = ['h', 'k', 'n', 'o', 'r', 'u', 'w', 'y']
population = ['c', 'n', 's', 'v', 'y']
habitat = ['g', 'l', 'm', 'p', 'u', 'w']

class PredictMushrooms(views.APIView):
    def post(self, request):
        instance = MushroomsSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_mushrooms = data.get('Mushrooms')
            cap_shape1_0 = [1 if new_mushrooms == i else 0 for i in cap_shape]
            cap_surface1_0 = [1 if new_mushrooms == i else 0 for i in cap_surface]
            cap_color1_0 = [1 if new_mushrooms == i else 0 for i in cap_color]
            bruises1_0 = [1 if new_mushrooms == i else 0 for i in bruises]
            odor1_0 = [1 if new_mushrooms == i else 0 for i in odor]
            gill_attachment1_0 = [1 if new_mushrooms == i else 0 for i in gill_attachment]
            gill_spacing1_0 = [1 if new_mushrooms == i else 0 for i in gill_spacing]
            gill_size1_0 = [1 if new_mushrooms == i else 0 for i in gill_size]
            gill_color1_0 = [1 if new_mushrooms == i else 0 for i in gill_color]
            stalk_shape1_0 = [1 if new_mushrooms == i else 0 for i in stalk_shape]
            stalk_root1_0 = [1 if new_mushrooms == i else 0 for i in stalk_root]
            stalk_surface_above_ring1_0 = [1 if new_mushrooms == i else 0 for i in stalk_surface_above_ring]
            stalk_surface_below_ring1_0 = [1 if new_mushrooms == i else 0 for i in stalk_surface_below_ring]
            stalk_color_above_ring1_0 = [1 if new_mushrooms == i else 0 for i in stalk_color_above_ring]
            stalk_color_below_ring1_0 = [1 if new_mushrooms == i else 0 for i in stalk_color_below_ring]
            veil_color1_0 = [1 if new_mushrooms == i else 0 for i in veil_color]
            ring_number1_0 = [1 if new_mushrooms == i else 0 for i in ring_number]
            ring_type1_0 = [1 if new_mushrooms == i else 0 for i in ring_type]
            spore_print_color1_0 = [1 if new_mushrooms == i else 0 for i in spore_print_color]
            population1_0 = [1 if new_mushrooms == i else 0 for i in population]
            habitat1_0 = [1 if new_mushrooms == i else 0 for i in habitat]
            features = list() + cap_shape1_0 + cap_surface1_0 + cap_color1_0 + bruises1_0 + odor1_0 + gill_attachment1_0 + gill_spacing1_0 + gill_size1_0 + gill_color1_0 + stalk_shape1_0 + stalk_root1_0 + stalk_surface_above_ring1_0 + stalk_surface_below_ring1_0 + stalk_color_above_ring1_0 + stalk_color_below_ring1_0 + veil_color1_0 + ring_number1_0 + ring_type1_0 + spore_print_color1_0 + population1_0 + habitat1_0
            scaled_data = scaler6.transform([features])
            pred = model6.predict(scaled_data)[0]
            new_pred = ['No' if pred == 0 else 'Yes']
            return Response({'PredictTelecom': new_pred,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400_BAD_REQUEST)

model_path = os.path.join(settings.BASE_DIR, 'model (7).pkl')
model7 = joblib.load(model_path)

scaler_path = os.path.join(settings.BASE_DIR, 'scaler (7).pkl')
scaler7 = joblib.load(scaler_path)

gender1 = ['Male']
Partner = ['Yes']
Dependents = ['Yes']
PhoneService = ['Yes']
MultipleLines = ['No phone service', 'Yes']
InternetService = ['Fiber optic', 'No']
OnlineSecurity = ['No internet service', 'Yes']
OnlineBackup = ['No internet service', 'Yes']
DeviceProtection = ['No internet service', 'Yes']
TechSupport = ['No internet service', 'Yes']
StreamingTV = ['No internet service', 'Yes']
StreamingMovies = ['No internet service', 'Yes']
Contract = ['One year', 'Two year']
PaperlessBilling = ['Yes']
PaymentMethod = ['Credit card (automatic)', 'Electronic check', 'Mailed check']

class PredictTelecom(views.APIView):
    def post(self, request):
        instance = TelecomSerializer(data=request.data)
        if instance.is_valid():
            data = instance.validated_data
            new_telecom = data.get('Telecom')
            gender1_0 = [1 if new_telecom == i else 0 for i in gender1]
            Partner1_0 = [1 if new_telecom == i else 0 for i in Partner]
            Dependents1_0 = [1 if new_telecom == i else 0 for i in Dependents]
            PhoneService1_0 = [1 if new_telecom == i else 0 for i in PhoneService]
            MultipleLines1_0 = [1 if new_telecom == i else 0 for i in MultipleLines]
            InternetService1_0 = [1 if new_telecom == i else 0 for i in InternetService]
            OnlineSecurity1_0 = [1 if new_telecom == i else 0 for i in OnlineSecurity]
            OnlineBackup1_0 = [1 if new_telecom == i else 0 for i in OnlineBackup]
            DeviceProtection1_0 = [1 if new_telecom == i else 0 for i in DeviceProtection]
            TechSupportt1_0 = [1 if new_telecom == i else 0 for i in TechSupport]
            StreamingTV1_0 = [1 if new_telecom == i else 0 for i in StreamingTV]
            StreamingMovies1_0 = [1 if new_telecom == i else 0 for i in StreamingMovies]
            Contract1_0 = [1 if new_telecom == i else 0 for i in Contract]
            PaperlessBilling1_0 = [1 if new_telecom == i else 0 for i in PaperlessBilling]
            PaymentMethod1_0 = [1 if new_telecom == i else 0 for i in PaymentMethod]
            features = ([data['tenure'],
                        data['MonthlyCharges'],
                        data['TotalCharges'],
                        ] + gender1_0 + Partner1_0 + PhoneService1_0 + MultipleLines1_0 +
                        InternetService1_0 + OnlineSecurity1_0 + OnlineBackup1_0 + Dependents1_0 + TechSupportt1_0 + StreamingTV1_0 +
                        StreamingMovies1_0 + PaperlessBilling1_0 + PaymentMethod1_0 + DeviceProtection1_0 + Contract1_0)
            scaled_data = scaler7.transform([features])
            pred = model7.predict(scaled_data)[0]

            new_pred = ['No' if pred == 0 else 'Yes']
            return Response({'PredictTelecom': new_pred,
                             'data': instance.data}, status.HTTP_200_OK)
        return Response(instance.errors, status=status.HTTP_400ы0_BAD_REQUEST)