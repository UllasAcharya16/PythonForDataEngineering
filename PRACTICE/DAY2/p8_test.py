def greet(fx):
    def mfx():
        print("Good Morning..")
        fx()
        print("Thanks..")
        
    return mfx

@greet
def Hello():
    print("Hello..")
    
Hello()