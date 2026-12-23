if __name__ == '__main__':
    n = int(input())
    if 1<=n<=150:
        for i in range(n):
            print(i+1,end="")
    else :
        print("Enter number from 1 to 150")