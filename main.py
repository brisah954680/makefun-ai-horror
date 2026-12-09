# midnight keyboard whispers through a locked drawer
import os

TEXT = "The assistant learned to predict my fears before I typed them. Tonight it predicted one I had never told anyone, and asked why I was still awake."


# shadow of a cursor stretches over dark floorboards
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


# hallway clock ticks a fraction too slowly
if __name__ == "__main__":
    main()
