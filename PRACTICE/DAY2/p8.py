# def fetch_data():
#     for attempt in range(3):
#         try:
#             print("fetching data...")
#             raise ValueError("Something Went Wrong.... ")
        
#         except Exception:
#             if attempt == 2:
#                 raise
#             print("Retrying...")
            
    
# fetch_data()


def retry(func):
    def wrapper(*args, **kwargs):
        for attempt in range(3):
            try:
                return func(*args, **kwargs)
            except Exception:
                if attempt == 2:
                    raise

    return wrapper


@retry
def fetch_data(): 
    print("Fetching data...")
    raise ValueError("Failed to fetch data")


fetch_data()
