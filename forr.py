#library management while loop
book1="Harry Potter"
book2="The Lord of the Rings"
book3="To Kill a Mockingbird"
book4="Pride and Prejudice"
book5="The Great Gatsby"
book6="Moby Dick"
books = [book1, book2, book3, book4, book5, book6]
for book in books:
    print(book)
#while loop
index = int(input("Enter the starting index (0-5): "))
member_name = input("Enter the member's name: ")
while index < len(books):
    if index >= 0 and index < len(books):
        print(f"{member_name} has borrowed {books[index]}")
        print(f"{member_name} must return {books[index]}")
        print(f"{member_name} must return rs.5 per day for {books[index]}")
        index += 1
    else:
        print("Invalid index. Please enter a valid index.")
        break
