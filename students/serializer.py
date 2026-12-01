from rest_framework import serializers
from .models import profile , complaint
from django.contrib.auth.models import User

class UserSerializers(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["username", "email", "password"]

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class StudentComplaintSerializer(serializers.ModelSerializer):

    class Meta:
        model = complaint
        fields = [
            "id",
            "category",
            "description",
            "image",
            "status",
            "student",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "status",
            "student",
            "created_at",
        ]


class AdminComplaintSerializer(serializers.ModelSerializer):

    student_name = serializers.CharField(
        source='student.username',
        read_only=True
    )

    class Meta:
        model = complaint
        fields = [
            "id",
            "category",
            "description",
            "image",
            "status",
            "student",
            "student_name",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "category",
            "description",
            "image",
            "student",
            "student_name",
            "created_at",
        ]
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = profile
        fields = [
            "id",
            "profile",
            "profile_photo",
            "student_category",
        ]
        read_only_fields = ["profile"]

