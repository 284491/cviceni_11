import random

def random_numbers(count, low=0, high=100):
    zoz=[random.randint(low, high) for _ in range(count)]
    return zoz
def bubble_sort(zoz):
    for i in range (len(zoz)):
        for y in range (len(zoz)-1):
            if zoz[y]>zoz[y+1]:
                zoz[y], zoz[y + 1]=zoz[y+1], zoz[y]
    return zoz
def selection_sort(zoz):
    zoznam=zoz.copy()
    for i in range (len(zoznam)):




def main():
    zoz = random_numbers(10)
    print(zoz)
    zoradene = bubble_sort(zoz)
    print(zoradene)


if __name__ == "__main__":
    main()
