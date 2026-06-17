from rest_framework import serializers
from .models import ConstructionCompany, Building, Comment


class ConstructionCompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionCompany
        fields = '__all__'


class BuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = '__all__'
        depth = 1


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        depth = 1




















# class ConstructionCompanySerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     name = serializers.CharField(max_length=255)
#
#     def create(self, validated_data):
#         company = ConstructionCompany.objects.create(**validated_data)
#         return company
#
#     def update(self, instance, validated_data):
#         instance.name = validated_data.get("name", instance.name)
#         instance.save()
#         return instance
#
#
# class BuildingSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     company = serializers.PrimaryKeyRelatedField(
#         queryset=ConstructionCompany.objects.all()
#     )
#     name = serializers.CharField(max_length=255)
#     address = serializers.CharField(max_length=255)
#
#     def create(self, validated_data):
#         building = Building.objects.create(**validated_data)
#         return building
#
#     def update(self, instance, validated_data):
#         instance.company = validated_data.get(
#             "company",
#             instance.company
#         )
#         instance.name = validated_data.get(
#             "name",
#             instance.name
#         )
#         instance.address = validated_data.get(
#             "address",
#             instance.address
#         )
#         instance.save()
#         return instance
#
# class CommentSerializer(serializers.Serializer):
#     id = serializers.IntegerField(read_only=True)
#     building = serializers.PrimaryKeyRelatedField(
#         queryset=Building.objects.all()
#     )
#     text = serializers.CharField()
#
#     def create(self, validated_data):
#         return Comment.objects.create(**validated_data)
#
#     def update(self, instance, validated_data):
#         instance.building = validated_data.get(
#             "building",
#             instance.building
#         )
#         instance.text = validated_data.get(
#             "text",
#             instance.text
#         )
#         instance.save()
#         return instance
