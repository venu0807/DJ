from rest_framework import serializers
from .models import Product, ProductImage


# class UserSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = CustomUser
#         fields = ('email','password')

#         def create(self, validated_data):
#             print(validated_data)
#             user = CustomUser(
#                 email = validated_data['email'],
#                 password = validated_data['password']
#             )
#             user.set_password(validated_data['password'])
#             user.save()
#             return user












class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class ProductCreateSerializer(serializers.ModelSerializer):
    prod_images = serializers.SerializerMethodField()


    def get_prod_images(self,obj):
        image_data = ProductImage.objects.filter(product_id = obj.id).values()
        return image_data

    class Meta:
        model = Product
        fields = '__all__'

    def create(self,validated_data):
        prod_image = self.context.get("view").request.FILES
        product_instance = Product.objects.create(
            name = validated_data["name"],
            desc = validated_data["desc"],
            price = validated_data["price"],
            offer = validated_data["offer"],
            rating = validated_data["rating"],
            email = validated_data["email"]
        )

        for images in prod_image.getlist('prod_images'):
            ProductImage.objects.create(product_id = product_instance, image=images)
        return product_instance
        
    def update(self, instance, validated_data):
        image_datas = self.context.get("view").request.FILES
        image_id = self.context["request"].data.get("pro_images_id")
        delete_image_ids =[]
        if image_id:
            extract_ids = image_id.replace("[", '').replace("]",'').replace(" ",'').split(',')
            for delete_id in extract_ids:
                delete_image_ids.append(int(delete_id))

        
        instance.name = validated_data.get("name", instance.name)
        instance.desc = validated_data.get("desc", instance.desc)
        instance.price = validated_data.get("price", instance.price)
        instance.offer = validated_data.get("offer", instance.offer)
        instance.rating = validated_data.get("rating", instance.rating)
        instance.email = validated_data.get("org_email", instance.email)
        instance.save()

        for images in image_datas.getlist('prod_images'):
            ProductImage.objects.create(product_id=instance, image=images)

        #delete the images by mentioned ids
        if delete_image_ids:
            ProductImage.objects.filter(product_id=instance, id__in=delete_image_ids).delete()

        return  instance