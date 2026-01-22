from router import route_query

if __name__ == "__main__":
    query = input("Enter your financial research query: ")
    result = route_query(query)
    print("\nFINAL REPORT:\n")
    print(result)
