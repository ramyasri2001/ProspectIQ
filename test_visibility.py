from visibility import find_business_information

result = find_business_information("Loonstyn Roofing")

print("\nBUSINESS INFORMATION")
print(result["answer"])

print("\nSOURCES")

for source in result["sources"]:
    print(source["title"])
    print(source["url"])
    print("-" * 50)