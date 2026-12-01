from django.shortcuts import render
from rest_framework.decorators import api_view,permission_classes,authentication_classes
from rest_framework.permissions import IsAuthenticated,AllowAny,IsAdminUser
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth import authenticate , login,logout
from rest_framework.response import Response
from rest_framework import status
from .serializer import UserSerializers,StudentComplaintSerializer,AdminComplaintSerializer,ProfileSerializer
from rest_framework.authtoken.models import Token
from .models import complaint,profile
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import User

@api_view(["POST"])
@permission_classes([AllowAny])
def register(request):
    serializer = UserSerializers(data = request.data)
    if serializer.is_valid():
            serializer.save()
            return Response({"message":"accout created","data":serializer.data} , status = status.HTTP_201_CREATED)
    return Response(serializer.errors , status = status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
@permission_classes([AllowAny])
def student_login(request):
      username = request.data.get("username")
      password = request.data.get("password")
      user = authenticate(request, username=username,password=password)
      if user is not None:
           login(request,user)
           token, created = Token.objects.get_or_create(user=user)


           return Response({"message":"logged in succesfully","token": token.key},status=status.HTTP_200_OK)

      return Response({"message":"invalid credentials"},status=status.HTTP_401_UNAUTHORIZED)

@api_view(["post"])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def student_logout(request):
      user = request.user
      Token.objects.filter(user=user).delete()
      return Response({"message":"logged out succesfully"},status=status.HTTP_200_OK)


def student_id_delete(request):
      pass

@api_view(["GET"])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def profile_view(request):
     user = profile.objects.get(profile=request.user)
     serializer = ProfileSerializer(user)
     return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["PATCH","PUT"])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def edit_profile_view(request):
    user = get_object_or_404(profile, profile=request.user)
    if request.method == "PATCH":   
        serializer = ProfileSerializer(user,data = request.data, partial = True)
    else:
         serializer = ProfileSerializer(user,data = request.data)

    if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["post"])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def complain_raise(request):
      serializer = StudentComplaintSerializer(data = request.data)
      if serializer.is_valid():
            serializer.save(student = request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def view_complain(request,pk=None):
    if pk:
        try:
            complain = complaint.objects.get(student=request.user,id=pk)
            serializer = StudentComplaintSerializer(complain)
            return Response(serializer.data, status=status.HTTP_200_OK)
            

        except complaint.DoesNotExist:
            return Response({"message":"this note is not exists"},status=status.HTTP_404_NOT_FOUND)
    complain = complaint.objects.filter(student=request.user)
    serializer = StudentComplaintSerializer(complain, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["PUT","PATCH"])      
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def edit_complain(request,pk):
     try:
        if complaint.objects.get(student=request.user,status ="resolved" ,id=pk) :
           return Response({"message":"your complain is resolved so you can not edit this"},status=status.HTTP_208_ALREADY_REPORTED)
        else:
          if request.method == "PUT":
             complain = complaint.objects.get(student=request.user ,id=pk)
             Serializers = StudentComplaintSerializer(complain,data = request.data)
             if Serializers.is_valid():
                Serializers.save(student=request.user)
                return Response(Serializers.data,status=status.HTTP_200_OK)
             return Response(Serializers.errors , status=status.HTTP_400_BAD_REQUEST)
          else:
             complain = complaint.objects.get(student=request.user ,id=pk)
             Serializers = StudentComplaintSerializer(complain, data = request.data, partial = True)
             if Serializers.is_valid():
                    Serializers.save(student=request.user)
                    return Response(Serializers.data,status=status.HTTP_200_OK)
             return Response(Serializers.errors , status=status.HTTP_400_BAD_REQUEST)
     except complaint.DoesNotExist:
          return Response({"message":"this note is not exists"},status=status.HTTP_404_NOT_FOUND)

@api_view(["DELETE"])     
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def delete_complain(request,pk):
     try:
        complain = complaint.objects.get(student=request.user , id=pk)
        complaint.delete()
        return Response({"message":"complain deleted succesfully"},status=status.HTTP_200_OK)
     except complaint.DoesNotExist:
               return Response({"message":"this note is not exists"},status=status.HTTP_404_NOT_FOUND)
     
@api_view(["GET"])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def resolved_complain(request):
    complain = complaint.objects.filter(student=request.user , status="resolved")
    serializer = StudentComplaintSerializer(complain,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)
          
@api_view(["PUT","PATCH"])
@permission_classes([IsAdminUser])
@authentication_classes([TokenAuthentication])
def edit_complain_admin(request,pk):
     try:
          complain = complaint.objects.get(id=pk)
     except complaint.DoesNotExist:
          return Response({"message":"this complain is not exist"},status=status.HTTP_404_NOT_FOUND)

     if request.method == "PATCH":
        serializer = AdminComplaintSerializer(complain,data=request.data,partial = True)
        if serializer.is_valid():
             serializer.save()
             return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     elif request.method == "PUT":
        serializer = AdminComplaintSerializer(complain,data=request.data)
        if serializer.is_valid():
                serializer.save()
                return Response(serializer.data,status=status.HTTP_200_OK)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
@api_view(["GET"])
@permission_classes([IsAdminUser])
@authentication_classes([TokenAuthentication])
def view_comlain_admin(request):
        complain = complaint.objects.all().order_by("created_at")
        serialzer = AdminComplaintSerializer(complain,many=True)
        return Response(serialzer.data,status=status.HTTP_200_OK)   

@api_view(["GET"])
@permission_classes([IsAuthenticated])
@authentication_classes([TokenAuthentication])
def admin_pending_complain(request):
    complain = complaint.objects.filter(status="pending")
    serializer = StudentComplaintSerializer(complain,many=True)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["POST"])
@permission_classes([AllowAny])
def admin_login(request):

    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(request,username=username,password=password)

    if user is not None and user.is_staff:

        token, created = Token.objects.get_or_create(user=user)

        return Response({"message": "Admin login successful","token": token.key}, status=status.HTTP_200_OK)

    return Response({"message": "Invalid admin credentials"}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(["PUT"])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def change_password(request):

    user = request.user

    old_password = request.data.get("old_password")
    new_password = request.data.get("new_password")

    if not old_password or not new_password:
        return Response({"error": "Both passwords are required"},status=status.HTTP_400_BAD_REQUEST)

    if not user.check_password(old_password):
         return Response({"error": "Current password is incorrect"},status=status.HTTP_400_BAD_REQUEST)

    user.set_password(new_password)
    user.save()

    Token.objects.filter(user=user).delete()

    return Response({"message": "Password changed successfully. Please login again."}, status=status.HTTP_200_OK)


