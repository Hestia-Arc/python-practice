# 
# import argparse

# # comments

# def get_args():
#     parser = argparse.ArgumentParser(description="Say Hi")
#     parser.add_argument('name', help='Name to greet')

#     return parser.parse_args()

# def main():
#     args = get_args()
#     print("Hello, " + args.name + "!")

# if __name__ == '__main__':
#     main()


# ------------------------------------
# val = 15
# for x in range(0, val):
#     if x != val - 1:
#         print(x, end = ", ") 
#     else:
#         print(x)
    
# def main():
#     txt = " hello, . world "
#     cn = txt.split()
#     rs = ""

#     for c in cn:

#         word = cl(c)

#         if word == " " or word == ".":
#             rs += "-"
#         else:
#             rs += word

#     print(rs)

# def cl(str):
#     rs = ""
#     for c in str:
#         if c == ",":
#             rs += ""
#         else:
#             rs += c
#     return rs

def makie(valList):
    if valList <= 0:
        print("Done here!")
        return
    
    print(valList)

    makie(valList-1)

def main():
    storeList = ["a", "b", "c"]
    makie(len(storeList))


if __name__ == '__main__':
    main()

# ----------

# def slug_maker(title):
#     txt = title.strip().lower()
#     rs = ""

#     for c in txt:
#         if c == "." or c == ",":
#             rs += ""
#         elif c == " ":
#             rs += "-"
#         else:
#             rs += c
    
#     return rs

