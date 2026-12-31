from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from .serializers import UserRegistrationSerializer

# APIVIEW - is a base class provided by DRF.
# We inherit from it to create own API endpoint.
# It provides HTTP req handling, authentication, permission and response processing. 
class UserRegistrationView(APIView):

    # AllowAny permits unauthenticated user to access this endpoint.
    permission_classes =[AllowAny]

    def post(self, request):
        # request.data contains the information submitted by teh client
        serializer = UserRegistrationSerializer(data=request.data)

        # is_valid() runs the serializer's validation process.
        if serializer.is_valid():

            # save() creates the user.
            # DRF internally calls the serializer's create()
            # method because this is a new user.
        
            # Our create() method uses User.objects.create_user()
            # which securely hashes the password.
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
        




