from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Person, Product


@api_view(['GET'])
def get_data(request):

    persons = Person.objects.all().values()
    products = Product.objects.all().values()

    data = {
        'persons': list(persons),
        'products': list(products)
    }

    return Response(data)

