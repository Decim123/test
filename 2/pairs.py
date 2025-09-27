from pyspark.sql import DataFrame, SparkSession

def get_product_category_pairs(products: DataFrame, 
                                         categories: DataFrame, 
                                         product_category_links: DataFrame) -> DataFrame:

    products_with_links = products.join(
        product_category_links, 
        products.product_id == product_category_links.product_id, 
        "left_outer"
    )

    result = products_with_links.join(
        categories, 
        products_with_links.category_id == categories.category_id, 
        "left_outer"
    ).select(
        products.product_name, 
        categories.category_name
    )
    
    return result

spark = SparkSession.builder.appName("ProductCategoryExample").getOrCreate()

# Данные продуктов
products_data = [(1, "Laptop"), (2, "Smartphone"), (3, "Book"), (4, "Chair")]
products_df = spark.createDataFrame(products_data, ["product_id", "product_name"])

# Данные категорий
categories_data = [(1, "Electronics"), (2, "Computers"), (3, "Furniture")]
categories_df = spark.createDataFrame(categories_data, ["category_id", "category_name"])

links_data = [
    (1, 1),
    (1, 2),
    (2, 1),
    (4, 3)
]
links_df = spark.createDataFrame(links_data, ["product_id", "category_id"])

if __name__ == '__main__':
    result = get_product_category_pairs(products_df, categories_df, links_df)
    result.show()