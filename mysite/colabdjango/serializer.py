from rest_framework import serializers
from .models import Student, House, Telecom, Titanic, Diabetes, Avocado, Mushrooms, Bank

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

class HouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = House
        fields = '__all__'

class TelecomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Telecom
        fields = '__all__'

class TitanicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Titanic
        fields = '__all__'

class DiabetesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Diabetes
        fields = '__all__'

class AvocadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avocado
        fields = '__all__'

class MushroomsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mushrooms
        fields = '__all__'

class BankSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bank
        fields = '__all__'