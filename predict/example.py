def func():
    try:
        i = 5 / 2
    except Exception as e:
        print(e)
    finally:
        print("fin")

func()
print("ok")

