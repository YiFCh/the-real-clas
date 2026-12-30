for row in [{}, {"n": "x"}, {"n": "2"}]:
    try:
        print(int(row["n"]))
    except KeyError:
        print("缺键")
    except ValueError:
        print("坏数字")
