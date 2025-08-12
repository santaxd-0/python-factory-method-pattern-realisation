from character_fabric.creator import WarriorCreator, MagicianCreator, ArcherCreator

creators = {
    "warrior": WarriorCreator,
    "magician": MagicianCreator,
    "archer": ArcherCreator
}

def main():
    character_type = input("Enter character type: ").lower()
    name = input("Enter your name: ")
    level = int(input("Enter your level: "))

    if character_type not in creators:
        print("Character doesn't exist!")
        return

    creator_class = creators[character_type]
    creator = creator_class(name, level)
    print(creator.view_stats())

if __name__ == '__main__':
    main()