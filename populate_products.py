import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task.settings')
django.setup()

from product.models import Product, Category

def populate():
    # Create Categories
    cat_men, _ = Category.objects.get_or_create(name='Men', slug='men')
    cat_women, _ = Category.objects.get_or_create(name='Women', slug='women')

    products_data = [
        {
            'name': 'Women Spring Wardrobe Collection',
            'category': cat_women,
            'price': 25.200,
            'discount_price': 63.000,
            'brand': 'Fashion',
            'description': 'Beautiful spring wardrobe collection for women featuring elegant clothing pieces.',
            'image': 'https://www.freepik.com/free-photo/still-life-spring-wardrobe-switch_44591424.htm',
            'material': 'Cotton',
            'length': 'Regular',
        },
        {
            'name': 'Women Spring Outfit Set',
            'category': cat_women,
            'price': 15.000,
            'discount_price': None,
            'brand': 'Chic',
            'description': 'Stylish spring outfit set perfect for the new season.',
            'image': 'https://www.freepik.com/free-photo/still-life-spring-wardrobe-switch_44591405.htm',
            'material': 'Cotton',
            'length': 'Long',
        },
        {
            'name': 'Men Casual Style Collection',
            'category': cat_men,
            'price': 12.500,
            'discount_price': 18.000,
            'brand': 'Casual',
            'description': 'Handsome casual outfit with modern style and sunglasses.',
            'image': 'https://www.freepik.com/free-photo/handsome-man-wearing-sunglasses-standing-grey-wall_7816465.htm',
            'material': 'Cotton Blend',
            'length': 'Regular',
        },
        {
            'name': 'Men Weekend Ready Outfit',
            'category': cat_men,
            'price': 45.000,
            'discount_price': 55.000,
            'brand': 'Elegant',
            'description': 'Perfect casual outfit for weekend activities, laid out and ready to wear.',
            'image': 'https://www.freepik.com/premium-photo/ready-weekend-high-angle-shot-casual-outfit-wooden-outfit_27665706.htm',
            'material': 'Mixed',
            'length': 'Regular',
        },
        {
            'name': 'Women Elegant Spring Ensemble',
            'category': cat_women,
            'price': 8.000,
            'discount_price': None,
            'brand': 'Sporty',
            'description': 'Elegant spring clothing ensemble for modern women.',
            'image': 'https://www.freepik.com/free-photo/still-life-spring-wardrobe-switch_44591405.htm',
            'material': 'Cotton',
            'length': 'Regular',
        },
    ]

    for p_data in products_data:
        product, created = Product.objects.get_or_create(
            name=p_data['name'],
            defaults=p_data
        )
        if created:
            print(f"Created product: {product.name}")
        else:
            print(f"Product already exists: {product.name}")

if __name__ == '__main__':
    populate()
