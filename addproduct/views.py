from django.shortcuts import render
from addproduct.models import AddInventory

# Create your views here.
def add_inventory (request):

    # AddInventory.objects.create(product_id = '123bread', 
    #                             product_name = 'Delicious bread 400g', 
    #                             product_category = "Baked Goods",
    #                             product_quantity = 30, 
    #                             product_price = 85,
    #                             product_description = "Healthy breakfast meal to give you energy all day long", 
    #                             product_img = 'product_test_img/bread_img.jfif',
    #                             )
    AddInventory.objects.create(product_id = '908 fish', 
                                    product_name = 'Delicious bread 400g', 
                                    product_category = "Baked Goods",
                                    product_quantity = 30, 
                                    product_price = 85,
                                    product_description = "Healthy breakfast meal to give you energy all day long", 
                                    product_img = 'product_test_img/bread_img.jfif',
                                    )
                                
    AddInventory.objects.create(product_id = '587bread', 
                                    product_name = 'Delicious bread 400g', 
                                    product_category = "Baked Goods",
                                    product_quantity = 30, 
                                    product_price = 85,
                                    product_description = "Healthy breakfast meal to give you energy all day long", 
                                    product_img = 'product_test_img/bread_img.jfif',
                                    )

    return render(request, 'add_inventory.html')


def show_product (request):
    products = AddInventory.objects.all()

    return render(request, 'view_products.html', {'products':products})