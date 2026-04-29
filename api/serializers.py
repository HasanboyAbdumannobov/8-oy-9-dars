from rest_framework import serializers

from .models import Category, Book, Comment, Review



class BookSerializerFor(serializers.ModelSerializer):
    
    class Meta:
        model = Book
        fields = ['id', 'category', 'title', 'price']
        read_only_fields = ['id',]



    def validate_price(self, value):
        
        if value <= 0:
            raise serializers.ValidationError("Narhi 0 dan kattta bolishi kerak")
        
        return value





class CategorySerializer(serializers.ModelSerializer):
    
    # books = serializers.StringRelatedField(many=True)
    
    # books = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    
    # books = serializers.HyperlinkedRelatedField(
    #     many=True,
    #     read_only=True,
    #     view_name='book-detail'
    # )
    
    # books = serializers.SlugRelatedField(
    #     many=True,
    #     read_only=True,
    #     slug_field='title'
    # )
    
    # url = serializers.HyperlinkedIdentityField(view_name = 'category-detail')
    
    
    
    books = BookSerializerFor(many=True)
    
    
    
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'books']
        read_only_fields = ['id',]



    # def create(self, validated_data):
    #     books = validated_data.pop('books')
    #     category = Category.objects.create(**validated_data)
    #     for book in books:
    #         Book.objects.create(**book, category=category)
    #     return category




class BookSerializer(serializers.ModelSerializer):
    
    categorys = CategorySerializer(many=True, read_only = True)
    review_name = serializers.CharField(source='review.name', default=None, read_only = True)
    
    class Meta:
        model = Book
        fields = ['id', 'category', 'title', 'review_name', 'price', 'categorys']

 
 
 
class BookSerializerForCategoryDetail(serializers.ModelSerializer):
    
    
    class Meta:
        model = Book
        exclude = ['category']

    


class CategorySerializerForDetail(serializers.ModelSerializer):
    
    books = BookSerializerForCategoryDetail(many=True, read_only=True)
    
    class Meta:
        model = Category
        fields = '__all__'



class ReviewSerializer(serializers.ModelSerializer):
    
        
    class Meta:
        model = Review
        fields = '__all__'





class CommentSerializer(serializers.ModelSerializer):
    
    category_name = serializers.CharField(source='book.category.name', read_only=True)
    
    
    class Meta:
        model = Comment
        fields = ['id', 'book', 'text', 'created_at', 'category_name']
        read_only_fields = ['id', 'created_at'] 