# 
import argparse

# comments

def get_args():
    parser = argparse.ArgumentParser(description="Say Hi")
    parser.add_argument('name', help='Name to greet')

    return parser.parse_args()

def main():
    args = get_args()
    print("Hello, " + args.name + "!")

if __name__ == '__main__':
    main()


# ------------------------------------
# val = 15
# for x in range(0, val):
#     if x != val - 1:
#         print(x, end = ", ") 
#     else:
#         print(x)
    
