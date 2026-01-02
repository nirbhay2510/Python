try:
    a=10/0
    print(a)
except Exception as e:
    print(e)
    print("Exception part")
else:
    print("Else part")
finally:
    print("Fianl part")