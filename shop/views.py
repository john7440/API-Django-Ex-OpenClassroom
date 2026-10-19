from rest_framework.response import Response
from rest_framework.views import APIView

from shop.models import Category
from shop.serializers import CategorySerializer


class CategoryView(APIView):

    def get(self, *args, **kwargs):
        queryset = Category.objects.all()
        seralizer = CategorySerializer(queryset, many=True)
        return Response(seralizer.data)