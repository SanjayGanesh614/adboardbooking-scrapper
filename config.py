API_URL = "https://railway.adboardbooking.com/api/typegraphql"

HEADERS = {
    "Content-Type": "application/json",
    "ApolloGraphQL-Client-Name": "adboard-booking-web",
    "ApolloGraphQL-Client-Version": "1.0"
}

CITY = "Hyderabad"

TAKE = 50              # boards per request
MAX_WORKERS = 8        # parallel pricing calls
REQUEST_DELAY = 0.2    # politeness delay
