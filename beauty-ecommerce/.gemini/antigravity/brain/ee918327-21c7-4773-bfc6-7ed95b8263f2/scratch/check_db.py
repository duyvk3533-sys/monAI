import pymysql

# Database connection details
DB_HOST = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com"
DB_PORT = 4000
DB_USER = "er5u1JAS4hp5cbx.root"
DB_PASS = "YODKvDna5B2aQlze"
DB_NAME = "beauty_ecommerce_prod"

def check_db():
    try:
        connection = pymysql.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASS,
            database=DB_NAME,
            ssl={"ca": None} # TiDB Cloud requires SSL usually, but let's try basic first
        )
        
        with connection.cursor() as cursor:
            # Count products
            cursor.execute("SELECT COUNT(*) FROM products")
            product_count = cursor.fetchone()[0]
            print(f"Total products: {product_count}")
            
            # Count categories
            cursor.execute("SELECT COUNT(*) FROM categories")
            category_count = cursor.fetchone()[0]
            print(f"Total categories: {category_count}")
            
            # Check inventory_receipts columns
            cursor.execute("DESCRIBE inventory_receipts")
            columns = cursor.fetchall()
            print("\nColumns in inventory_receipts:")
            for col in columns:
                print(f"Field: {col[0]}, Type: {col[1]}, Null: {col[2]}, Key: {col[3]}, Default: {col[4]}, Extra: {col[5]}")

            # Check inventory_adjustments columns
            cursor.execute("DESCRIBE inventory_adjustments")
            columns = cursor.fetchall()
            print("\nColumns in inventory_adjustments:")
            for col in columns:
                print(f"Field: {col[0]}, Type: {col[1]}, Null: {col[2]}, Key: {col[3]}, Default: {col[4]}, Extra: {col[5]}")
                
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'connection' in locals():
            connection.close()

if __name__ == "__main__":
    check_db()
