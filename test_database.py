from database import get_prospects

try:

    records = get_prospects()

    print("Supabase connection successful!")
    print("Total records:", len(records))

except Exception as e:

    print("Database connection failed:", str(e))