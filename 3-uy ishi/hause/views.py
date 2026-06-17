from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView

from .serializers import ConstructionCompanySerializer, BuildingSerializer
from .models import ConstructionCompany, Building


class CompanyApiView(ListCreateAPIView):
    queryset = ConstructionCompany.objects.all()
    serializer_class = ConstructionCompanySerializer


class CompanyDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = ConstructionCompany.objects.all()
    serializer_class = ConstructionCompanySerializer


class BuildingApiView(ListCreateAPIView):

    def get_queryset(self):
        company_id = self.kwargs.get("company_id")
        if company_id:
            return Building.objects.filter(company_id=company_id)
        return Building.objects.all()


class BuildingDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer






























# from django.forms import model_to_dict
# from google.auth.aio.transport.aiohttp import Request
# from rest_framework.views import APIView
# from rest_framework.response import Response
#
# from rest_framework import status
# from .models import ConstructionCompany, Building, Comment
# from .serializers import ConstructionCompanySerializer, BuildingSerializer, CommentSerializer
# from rest_framework.generics import get_object_or_404
#
#
# class ConstructionCompanyApiView(APIView):
#     def get(self, request, pk: int = None):
#         if not pk:
#             categories = ConstructionCompany.objects.all()
#             return Response(ConstructionCompanySerializer(categories, many=True).data)
#         else:
#             return Response(ConstructionCompanySerializer(ConstructionCompany.objects.get(pk=pk)).data)
#
#     def post(self, request, pk: int = None):
#         if not pk:
#             serializer = ConstructionCompanySerializer(data=request.data)
#             serializer.is_valid(raise_exception=True)
#             company = serializer.save()
#             return Response(ConstructionCompanySerializer(company).data)
#         else:
#             return Response({'message': 'Method POST not allawed '},
#                             status=status.HTTP_405_METHOD_NOT_ALLOWED)
#
#     def put(self, requset: Request, pk: int = None):
#         if not pk:
#             return Response({'message': 'Method POST not allawed '},
#                             status=status.HTTP_405_METHOD_NOT_ALLOWED)
#         else:
#             company = get_object_or_404(ConstructionCompany, pk=pk)
#             serializer = ConstructionCompanySerializer(data=requset.data, instance=company)
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#             return Response(ConstructionCompanySerializer(company).data)
#
#     def delete(self, request: Request, pk: int = None):
#         company = get_object_or_404(ConstructionCompany, pk=pk)
#         return Response({'message': 'ConstructionCompany Deleted Successful!!!'}, status=status.HTTP_204_NO_CONTENT)
#
#
# class BuildingApiView(APIView):
#
#     def get(self, request, pk: int = None):
#         if not pk:
#             buildings = Building.objects.all()
#             return Response(
#                 BuildingSerializer(buildings, many=True).data
#             )
#         else:
#             building = get_object_or_404(Building, pk=pk)
#             return Response(
#                 BuildingSerializer(building).data
#             )
#
#     def post(self, request, pk: int = None):
#         if not pk:
#             serializer = BuildingSerializer(data=request.data)
#             serializer.is_valid(raise_exception=True)
#             building = serializer.save()
#
#             return Response(
#                 BuildingSerializer(building).data
#             )
#         else:
#             return Response(
#                 {'message': 'Method POST not allowed'},
#                 status=status.HTTP_405_METHOD_NOT_ALLOWED
#             )
#
#     def put(self, request: Request, pk: int = None):
#         if not pk:
#             return Response(
#                 {'message': 'Method PUT not allowed'},
#                 status=status.HTTP_405_METHOD_NOT_ALLOWED
#             )
#         else:
#             building = get_object_or_404(Building, pk=pk)
#
#             serializer = BuildingSerializer(
#                 instance=building,
#                 data=request.data
#             )
#
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#
#             return Response(
#                 BuildingSerializer(building).data
#             )
#
#     def delete(self, request: Request, pk: int = None):
#         building = get_object_or_404(Building, pk=pk)
#         building.delete()
#
#         return Response(
#             {'message': 'Building Deleted Successfully!'},
#             status=status.HTTP_204_NO_CONTENT
#         )
#
# class CommentApiView(APIView):
#
#     def get(self, request, pk: int = None):
#         if not pk:
#             comments = Comment.objects.all()
#             return Response(
#                 CommentSerializer(comments, many=True).data
#             )
#         else:
#             comment = get_object_or_404(Comment, pk=pk)
#             return Response(
#                 CommentSerializer(comment).data
#             )
#
#     def post(self, request, pk: int = None):
#         if not pk:
#             serializer = CommentSerializer(data=request.data)
#             serializer.is_valid(raise_exception=True)
#             comment = serializer.save()
#
#             return Response(
#                 CommentSerializer(comment).data
#             )
#         else:
#             return Response(
#                 {'message': 'Method POST not allowed'},
#                 status=status.HTTP_405_METHOD_NOT_ALLOWED
#             )
#
#     def put(self, request: Request, pk: int = None):
#         if not pk:
#             return Response(
#                 {'message': 'Method PUT not allowed'},
#                 status=status.HTTP_405_METHOD_NOT_ALLOWED
#             )
#         else:
#             comment = get_object_or_404(Comment, pk=pk)
#
#             serializer = CommentSerializer(
#                 instance=comment,
#                 data=request.data
#             )
#
#             serializer.is_valid(raise_exception=True)
#             serializer.save()
#
#             return Response(
#                 CommentSerializer(comment).data
#             )
#
#     def delete(self, request: Request, pk: int = None):
#         comment = get_object_or_404(Comment, pk=pk)
#         comment.delete()
#
#         return Response(
#             {'message': 'Comment Deleted Successfully!'},
#             status=status.HTTP_204_NO_CONTENT
#         )
